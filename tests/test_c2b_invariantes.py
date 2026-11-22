"""Contratos de prueba C2B; los escenarios sintéticos no aprueban filtros C."""

import csv
import io
import json
import math
import unicodedata
import unittest
from collections import Counter
from contextlib import redirect_stdout
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data/raw/Chicago_Energy_Benchmarking_20261119.csv"
NOTEBOOK = ROOT / "notebooks/02_limpieza_transformacion.ipynb"
CSV_SHA = "29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4"
NOTEBOOK_LF_SHA = "a95c68a422ae001838027e4a4bd9e444a46bfbea7e512c04e8c7dbc4995f5265"
CELDAS_C2A = (2, 4, 6, 8, 10, 14, 16, 18)
CELDAS_R5R = (21, 23, 25, 27)
CELDAS_R5W = (29, 31)
CELDAS_R5AC = (33,)
CELDAS_R5AI = (35, 37, 39, 41)
CLAVES = ["ID", "Data Year", "Row_ID"]
Numero = int | float | None
SerieAnual = dict[str, dict[int, Numero]]


def cargar_c2a() -> dict[str, Any]:
    # Ejecutar únicamente celdas inspeccionadas de la versión integrada, no un notebook editado.
    raw = NOTEBOOK.read_bytes()
    if sha256(raw.replace(b"\r\n", b"\n")).hexdigest() != NOTEBOOK_LF_SHA:
        raise AssertionError("Notebook 02 distinto de la versión C2A auditada")
    if sha256(CSV.read_bytes()).hexdigest() != CSV_SHA:
        raise AssertionError("SHA-256 del CSV distinto del original auditado")
    cells = json.loads(raw)["cells"]
    env: dict[str, Any] = {}
    with redirect_stdout(io.StringIO()):
        for i in (
            *CELDAS_C2A,
            *CELDAS_R5R,
            *CELDAS_R5W,
            *CELDAS_R5AC,
            *CELDAS_R5AI,
            43,
        ):
            cell = cells[i - 1]
            if cell["cell_type"] != "code":
                raise AssertionError(f"Se esperaba código de C2A en la celda {i}")
            source = "".join(cell["source"])
            if i == 2:
                # C2A admite configurar la ruta. Fijarla evita seleccionar otro CSV por cwd.
                if source.count("CSV_PATH = None") != 1:
                    raise AssertionError("Configuración de CSV_PATH inesperada")
                source = source.replace("CSV_PATH = None", f"CSV_PATH = {str(CSV)!r}")
            exec(compile(source, f"{NOTEBOOK.name}:celda-{i}", "exec"), env)  # nosec B102
    return env


def no_negativo(x: Numero) -> bool:
    return x is not None and x >= 0


def positivo(x: Numero) -> bool:
    return x is not None and x > 0


def dentro(x: Numero, minimo: int, maximo: int) -> bool:
    return x is not None and minimo <= x <= maximo


def intervalo_superficie(area: int) -> int | None:
    # Cortes del piloto R2B, no una estratificación aprobada.
    if area <= 0:
        return None
    return next(
        (
            i
            for i, maximo in enumerate((50_000, 100_000, 200_000, 500_000))
            if area <= maximo
        ),
        4,
    )


def pares_consecutivos(
    series: SerieAnual, valida: Callable[[Numero], bool]
) -> set[tuple[str, int, int]]:
    return {
        (ident, a, a + 1)
        for ident, anios in series.items()
        for a, valor in anios.items()
        if valida(valor) and a + 1 in anios and valida(anios[a + 1])
    }


class EscenariosSinteticos(unittest.TestCase):
    """Ejemplos ejecutables independientes del CSV y del notebook."""

    def comprobar_particion(
        self,
        universo: set[str],
        candidatos: set[str],
        motivos: dict[str, set[str]],
        esperados: dict[str, set[str]],
        solapados: set[str],
    ) -> None:
        self.assertLessEqual(candidatos, universo)
        no_candidatos = universo - candidatos
        exclusiva: dict[str, set[str]] = {}
        asignados: set[str] = set()
        for nombre, bruto in motivos.items():
            exclusiva[nombre] = bruto - asignados
            asignados.update(bruto)
        frecuencias = Counter(fila for bruto in motivos.values() for fila in bruto)
        self.assertEqual(exclusiva, esperados)
        self.assertEqual(asignados, no_candidatos)
        self.assertEqual(sum(map(len, exclusiva.values())), len(no_candidatos))
        self.assertEqual(len(candidatos) + len(asignados), len(universo))
        self.assertEqual({fila for fila, n in frecuencias.items() if n > 1}, solapados)

    def test_p1_limites_superficie(self):
        casos = {
            0: None,
            1: 0,
            50_000: 0,
            50_001: 1,
            100_000: 1,
            100_001: 2,
            200_000: 2,
            200_001: 3,
            500_000: 3,
            500_001: 4,
        }
        self.assertEqual({area: intervalo_superficie(area) for area in casos}, casos)

    def test_p1_p5_tamanos_de_grupo_solo_sensibilidad(self):
        tamanos = (9, 10, 19, 20, 29, 30)
        grupos = Counter(
            (2023, f"uso-{i}", 0) for i, n in enumerate(tamanos) for _ in range(n)
        )
        for minimo, grupos_esperados, filas in ((10, 5, 108), (20, 3, 79), (30, 1, 30)):
            with self.subTest(minimo=minimo):
                pasan = [n for n in grupos.values() if n >= minimo]
                self.assertEqual((len(pasan), sum(pasan)), (grupos_esperados, filas))
        self.assertEqual(sum(grupos.values()), 117)

    def test_p2_aplicabilidad_y_ausencia_no_son_lo_mismo(self):
        # año, estrellas, uso, EUI: corte temporal del campo documentado en C2A.
        filas = [
            (2017, None, "Oficina", 1),
            (2018, None, "Oficina", None),
            (2018, 0, "Not Available", 0),
            (2018, 2.5, None, 1),
        ]
        antes_del_campo = {
            i for i, (y, s, _, _) in enumerate(filas) if y < 2018 and s is None
        }
        faltante_en_periodo = {
            i for i, (y, s, _, _) in enumerate(filas) if y >= 2018 and s is None
        }
        self.assertEqual(
            (len(filas), antes_del_campo, faltante_en_periodo), (4, {0}, {1})
        )
        self.assertEqual({i for i, (_, s, _, _) in enumerate(filas) if s == 0}, {2})
        self.assertEqual(
            {i for i, (_, _, t, _) in enumerate(filas) if t == "Not Available"}, {2}
        )
        self.assertEqual({i for i, (_, _, t, _) in enumerate(filas) if t is None}, {3})
        self.assertEqual({i for i, (_, _, _, e) in enumerate(filas) if e == 0}, {2})

    def test_p3_score_entre_uno_y_cien_sin_imputar(self):
        filas = [
            (None, 1, 1),
            (0, 1, 1),
            (1, 0, 0),
            (100, 1, 1),
            (101, 1, 1),
            (50, 1, None),
        ]
        a = {i for i, row in enumerate(filas) if None not in row}
        b = {
            i
            for i, (s, e, g) in enumerate(filas)
            if dentro(s, 1, 100) and no_negativo(e) and no_negativo(g)
        }
        self.assertEqual((a, b), ({1, 2, 3, 4}, {2, 3}))
        self.assertIsNone(filas[0][0])

    def test_p4_cortes_pares_y_panel_no_comparten_denominador(self):
        eui: SerieAnual = {
            "A": {2021: 1, 2022: 3, 2023: 2},
            "B": {2021: 3, 2023: 1},
            "C": {2021: 0, 2022: 2},
            "D": {2021: None, 2022: 1},
            "E": {2021: -1, 2022: 3},
        }
        cortes = [
            sum(y in valores for valores in eui.values()) for y in (2021, 2022, 2023)
        ]
        espera = {("A", 2021, 2022), ("A", 2022, 2023)}
        self.assertEqual(cortes, [5, 4, 2])
        # La serie no necesita área; el 10 % no interviene.
        self.assertEqual(pares_consecutivos(eui, positivo), espera)
        self.assertEqual(
            pares_consecutivos(eui, no_negativo), espera | {("C", 2021, 2022)}
        )
        panel = {
            k
            for k, v in eui.items()
            if all(positivo(v.get(y)) for y in (2021, 2022, 2023))
        }
        self.assertEqual(panel, {"A"})

    def test_p5_ambas_eui_en_las_mismas_filas(self):
        filas: dict[str, tuple[Numero, Numero]] = {
            "ambas": (1, 2),
            "sin_eui": (None, 3),
            "sin_normalizada": (4, None),
            "cero": (0, 2),
            "negativa": (-1, 2),
        }
        a = {k for k, v in filas.items() if None not in v}
        b = {k for k, v in filas.items() if all(no_negativo(x) for x in v)}
        positiva = {k for k, v in filas.items() if all(positivo(x) for x in v)}
        proyecciones = [{k: filas[k][i] for k in filas if k in b} for i in (0, 1)]
        self.assertEqual(
            (a, b, positiva),
            ({"ambas", "cero", "negativa"}, {"ambas", "cero"}, {"ambas"}),
        )
        self.assertEqual(set(proyecciones[0]), set(proyecciones[1]))

    def test_p6_etiqueta_coordenadas_y_unidades_distintas(self):
        # etiqueta literal, coordenadas, ubicación corroborada, GEI total, intensidad GEI
        filas = [
            ("Loop", (41.88, -87.63), False, 0, None),
            ("LOOP", None, False, None, 0),
            (None, (41.88, -87.63), True, 2, 3),
        ]
        literal = Counter(etiqueta for etiqueta, *_ in filas)
        comparacion = [
            unicodedata.normalize("NFC", s).casefold()
            for s, *_ in filas
            if s is not None
        ]
        self.assertEqual(
            (literal, comparacion),
            (Counter({"Loop": 1, "LOOP": 1, None: 1}), ["loop", "loop"]),
        )
        self.assertEqual({i for i, (_, xy, _, _, _) in enumerate(filas) if xy}, {0, 2})
        self.assertEqual(
            {i for i, (_, _, validada, _, _) in enumerate(filas) if validada}, {2}
        )
        self.assertEqual(
            {i for i, (*_, g, _) in enumerate(filas) if g is not None}, {0, 2}
        )
        self.assertEqual(
            {i for i, (*_, g) in enumerate(filas) if g is not None}, {1, 2}
        )

    def test_p7_escenarios_y_motivos_exclusivos(self):
        # electricidad, gas, uso, intensidad GEI; no se calcula M3 ni M4.
        filas: dict[str, tuple[Numero, Numero, str | None, Numero]] = {
            "solo_electricidad": (1, 0, "A", 0),
            "solo_gas": (0, 1, "A", 1),
            "faltante_negativo": (None, -1, "A", 1),
            "negativo": (-1, 2, "A", 1),
            "dos_ceros": (0, 0, "A", 1),
            "sin_uso_ni_gei": (1, 1, "Not Available", None),
            "sin_gei": (1, 1, "A", None),
            "gei_negativo": (1, 1, "A", -1),
        }
        observadas = {
            k for k, (e, g, _, _) in filas.items() if e is not None and g is not None
        }
        tecnica = {
            k
            for k, (e, g, _, _) in filas.items()
            if no_negativo(e) and no_negativo(g) and (positivo(e) or positivo(g))
        }
        conjunta = {
            k
            for k, (_, _, u, ghg) in filas.items()
            if k in tecnica and u not in (None, "Not Available") and no_negativo(ghg)
        }
        self.assertEqual(conjunta, {"solo_electricidad", "solo_gas"})
        self.assertEqual(observadas, set(filas) - {"faltante_negativo"})
        motivos = {
            "faltante": set(filas) - observadas,
            "negativo": {
                k
                for k, (e, g, _, _) in filas.items()
                if any(x is not None and x < 0 for x in (e, g))
            },
            "doble_cero": {k for k, (e, g, _, _) in filas.items() if e == g == 0},
        }
        exclusivos = {
            "faltante": {"faltante_negativo"},
            "negativo": {"negativo"},
            "doble_cero": {"dos_ceros"},
        }
        self.comprobar_particion(
            set(filas), tecnica, motivos, exclusivos, {"faltante_negativo"}
        )
        motivos["uso"] = {
            k for k, (_, _, u, _) in filas.items() if u in (None, "Not Available")
        }
        motivos["intensidad"] = {
            k for k, (*_, g) in filas.items() if not no_negativo(g)
        }
        self.assertEqual(
            {k: len(v) for k, v in motivos.items()},
            {"faltante": 1, "negativo": 2, "doble_cero": 1, "uso": 1, "intensidad": 3},
        )
        exclusivos.update(
            uso={"sin_uso_ni_gei"}, intensidad={"sin_gei", "gei_negativo"}
        )
        self.comprobar_particion(
            set(filas),
            conjunta,
            motivos,
            exclusivos,
            {"faltante_negativo", "sin_uso_ni_gei"},
        )

    def test_p8_predicados_de_anio_no_son_edad_ni_cobertura_energetica(self):
        # año construido, año reportado, edificios, EUI
        filas = [
            (1692, 2023, 1, 1),
            (1800, 2023, 2, None),
            (2023, 2023, 1, 0),
            (2024, 2023, None, 3),
            (0, 2023, 1, 3),
            (None, 2023, 2, 3),
        ]
        coherente = {i for i, (b, a, _, _) in enumerate(filas) if dentro(b, 1, a)}
        umbral_1800 = {i for i, (b, a, _, _) in enumerate(filas) if dentro(b, 1800, a)}
        conjunta = {i for i in coherente if no_negativo(filas[i][3])}
        campus = {i for i, (_, _, n, _) in enumerate(filas) if n is not None and n > 1}
        self.assertEqual(
            (coherente, umbral_1800, conjunta, campus),
            ({0, 1, 2}, {1, 2}, {0, 2}, {1, 5}),
        )
        self.assertIsNone(filas[3][2])

    def test_p9_disponibilidad_longitudinal_no_es_permanencia(self):
        gei: SerieAnual = {
            "A": {2021: 0, 2022: 1},
            "B": {2021: 20, 2023: 1},
            "C": {2021: None, 2022: 2},
        }
        repetidos = {
            k for k, v in gei.items() if sum(no_negativo(x) for x in v.values()) >= 2
        }
        self.assertEqual(repetidos, {"A", "B"})
        self.assertEqual(pares_consecutivos(gei, no_negativo), {("A", 2021, 2022)})
        self.assertEqual(pares_consecutivos(gei, positivo), set())
        # No hay clasificación de grandes emisores inferida de esos pares.

    def test_p10_cero_fracciones_exencion_y_ventanas(self):
        estrellas: SerieAnual = {
            "completa_con_caida": {
                2018: 2.5,
                2019: 1,
                2020: 2,
                2021: 3,
                2022: 3,
                2023: 4,
            },
            "solo_extremos": {2018: 1, 2023: 3.5},
            "cero": {2018: 0, 2023: 4},
            "faltante": {2018: None, 2023: 2},
            "fuera_de_rango": {2018: 0.5, 2023: 4},
        }
        extremos = {
            k
            for k, v in estrellas.items()
            if all(dentro(v.get(y), 1, 4) for y in (2018, 2023))
        }
        completa = {
            k
            for k, v in estrellas.items()
            if all(dentro(v.get(y), 1, 4) for y in range(2018, 2024))
        }
        self.assertEqual(extremos, {"completa_con_caida", "solo_extremos"})
        self.assertEqual(completa, {"completa_con_caida"})
        self.assertEqual(
            [estrellas["completa_con_caida"][y] for y in (2018, 2019, 2023)],
            [2.5, 1, 4],
        )
        self.assertIsNone(estrellas["faltante"][2018])
        self.assertNotIn(2019, estrellas["solo_extremos"])
        exenciones = {"desconocida": None, "explícita no": False, "explícita sí": True}
        self.assertEqual(
            {k for k, v in exenciones.items() if v is False}, {"explícita no"}
        )
        self.assertEqual(
            {k for k, v in exenciones.items() if v is None}, {"desconocida"}
        )


class InvariantesCSVOriginal(unittest.TestCase):
    """Regresión sobre el CSV auditado y las variables calculadas por C2A."""

    c2a: dict[str, Any]

    @classmethod
    def setUpClass(cls) -> None:
        cls.c2a = cargar_c2a()

    def test_integridad_dimensiones_y_ausencias(self):
        original = self.c2a["original"]
        self.assertEqual(sha256(CSV.read_bytes()).hexdigest(), CSV_SHA)
        self.assertEqual(original.shape, (28_329, 30))
        self.assertEqual(int(original.isna().to_numpy().sum()), 197_703)

    def test_claves_preservadas_y_unicas(self):
        original, datos, pd = (self.c2a[k] for k in ("original", "datos", "pd"))
        self.assertFalse(datos[CLAVES].isna().any().any())
        self.assertFalse(datos.duplicated(["ID", "Data Year"]).any())
        self.assertTrue(datos["Row_ID"].is_unique)
        pd.testing.assert_frame_equal(datos[CLAVES].astype("string"), original[CLAVES])
        pd.testing.assert_series_equal(
            datos["Data Year"].astype("string") + "-" + datos["ID"],
            datos["Row_ID"],
            check_names=False,
        )

    def test_original_literal_y_posiciones_nulas_preservadas(self):
        original, datos, pd = (self.c2a[k] for k in ("original", "datos", "pd"))
        with CSV.open(newline="", encoding="utf-8") as archivo:
            literal = csv.reader(archivo)
            self.assertEqual(next(literal), list(original.columns))
            # zip estricto detecta filas añadidas/omitidas y compara texto y orden con la fuente.
            for i, (raw, row) in enumerate(
                zip(
                    literal,
                    original.fillna("").itertuples(index=False, name=None),
                    strict=True,
                )
            ):
                self.assertEqual(tuple(raw), row, f"Fila física de datos {i + 1}")
        pd.testing.assert_frame_equal(datos.isna(), original.isna())
        pd.testing.assert_frame_equal(
            datos[self.c2a["texto"]], original[self.c2a["texto"]]
        )

    def test_conversiones_no_cambian_magnitudes(self):
        original, datos, magnitudes, convertidas = (
            self.c2a[k] for k in ("original", "datos", "magnitudes", "convertidas")
        )
        self.assertEqual(len(set(convertidas)), 20)
        for nombre in convertidas:
            with self.subTest(columna=nombre):
                observadas = original[nombre].dropna()
                magnitud = nombre in magnitudes
                for i, (texto, valor) in enumerate(
                    zip(observadas, datos.loc[observadas.index, nombre], strict=True)
                ):
                    decimal = Decimal(
                        (texto.replace(".", "") if magnitud else texto).replace(
                            ",", "."
                        )
                    )
                    conserva = (
                        int(decimal) == valor
                        if nombre in self.c2a["enteros"]
                        else math.isclose(
                            float(decimal), valor, rel_tol=1e-14, abs_tol=0
                        )
                    )
                    if not conserva:
                        self.fail(
                            f"{nombre}: conversión incoherente en el valor observado {i + 1}"
                        )

    def test_matriz_ab_p1_a_p10_unidades_y_denominadores(self):
        esperados = dict(
            zip(
                [f"P{i}" for i in range(1, 11)],
                [
                    22_692,
                    28_329,
                    18_595,
                    22_870,
                    21_759,
                    21_532,
                    0,
                    21_705,
                    21_714,
                    2_727,
                ],
                strict=True,
            )
        )
        tabla = self.c2a["matriz_cobertura"].set_index("P")
        self.assertEqual(set(tabla.index), set(esperados))
        for pregunta, n in esperados.items():
            with self.subTest(pregunta=pregunta):
                fila = tabla.loc[pregunta]
                unidad, base = (
                    ("propiedad emparejada", 3_745)
                    if pregunta == "P10"
                    else ("propiedad-año", 28_329)
                )
                self.assertEqual(
                    (fila["unidad"], fila["base"], fila["A_obs"], fila["B_sin_alerta"]),
                    (unidad, base, n, n),
                )

    def test_ab_particiones_pares_panel_y_escenarios_de_apoyo(self):
        for clave in (
            "matriz_cobertura",
            "cobertura_anual",
            "cobertura_panel",
            "cobertura_complementaria",
        ):
            tabla = self.c2a[clave]
            self.assertTrue((tabla.A_obs + tabla.sin_info == tabla.base).all(), clave)
            self.assertTrue(
                (tabla.B_sin_alerta + tabla.B_alerta == tabla.A_obs).all(), clave
            )
            self.assertTrue(tabla.B_sin_alerta.between(0, tabla.A_obs).all(), clave)
        p4 = self.c2a["p4_fijo"]
        self.assertEqual(
            (p4["base"], p4["filas_en_todos_los_anios"], p4["A_obs"]), (3_852, 208, 140)
        )
        self.assertEqual(self.c2a["total_pares_eui"], 18_134)
        anual = self.c2a["cobertura_anual"].groupby("P")["base"].sum().to_dict()
        self.assertEqual(anual, {"P4": 28_329, "P9": 28_329, "P10": 21_051})
        tabla = self.c2a["cobertura_complementaria"]
        # Dos escenarios de P7 con controles técnicos; B no es una regla C.
        for nombre, a, b in (
            ("Electricidad y gas", 21_484, 21_372),
            ("Electricidad, gas, tipo e intensidad GEI", 20_272, 20_271),
        ):
            fila = tabla.loc[tabla["escenario"].eq(nombre)].iloc[0]
            self.assertEqual((fila.base, fila.A_obs, fila.B_sin_alerta), (28_329, a, b))
        estrellas = self.c2a["cobertura_estrellas"]
        self.assertEqual(estrellas.ID_base.tolist(), [3_745, 3_803])
        self.assertEqual(estrellas.A_obs.tolist(), [2_727, 2_521])
        self.assertEqual(estrellas.A_solo_calificaciones_1_a_4.tolist(), [2_133, 1_398])

    def test_alertas_c1_no_recortan_globalmente_el_universo(self):
        marcas, datos = self.c2a["marcas"], self.c2a["datos"]
        self.assertEqual(
            marcas.sum().to_dict(),
            {
                "R1": 5_257,
                "R2": 1_362,
                "R3": 15,
                "Marcadas": 6_634,
                "No marcadas": 21_695,
            },
        )
        self.assertTrue(marcas.index.equals(datos.index))
        self.assertTrue(marcas[["R1", "R2", "R3"]].sum(axis=1).le(1).all())
        self.assertEqual(int(self.c2a["universo_completo"].sum()), len(datos))
        self.assertEqual(
            int((self.c2a["universo_completo"] & marcas["Marcadas"]).sum()), 6_634
        )

    def test_piloto_r5r_conserva_unidades_y_reconcilia_motivos(self):
        resumen, motivos, vistas = (
            self.c2a[k] for k in ("resumen_r5r", "motivos_r5r", "vistas_r5r")
        )
        esperados = {
            "P4_cortes": ("propiedad-año", 28_329, 22_870, [5_459, 0, 0]),
            "P4_pares": ("ID × ventana", 28_686, 18_134, [4_395, 6_157, 0, 0]),
            "P4_panel": ("ID", 3_852, 140, [3_644, 68, 0, 0]),
            "P4_cortes_sensibilidad": (
                "propiedad-año",
                28_329,
                22_865,
                [5_459, 0, 0, 5],
            ),
            "P4_pares_sensibilidad": (
                "ID × ventana",
                28_686,
                18_129,
                [4_395, 6_157, 0, 0, 5],
            ),
            "P4_panel_sensibilidad": ("ID", 3_852, 140, [3_644, 68, 0, 0, 0]),
            "P7_dos_fuentes": ("propiedad-año", 28_329, 21_372, [5_316, 1_529, 1, 111]),
            "P7_uso_gei": (
                "propiedad-año",
                28_329,
                20_271,
                [5_316, 1_529, 1, 111, 176, 925, 0],
            ),
            "P10_extremos": ("ID", 3_745, 2_133, [622, 396, 594, 0]),
            "P10_continuidad": ("ID", 3_803, 1_398, [727, 555, 1_123, 0]),
        }
        self.assertEqual(
            set(resumen),
            set(esperados)
            | {"P1_contexto_r5w", "P5_pares_observados_r5w", "P5_contexto_r5w"}
            | {"P6.3_contexto_r5ac", "P6.6_contexto_r5ac", "P6.9_contexto_r5ac"}
            | {
                "P2.1_r5ai",
                "P2.3_r5ai",
                "P3.1_r5ai",
                "P3.2_r5ai",
                "P3.6_r5ai",
                "P8.1_r5ai",
                "P8.4_r5ai",
                "P9.1_r5ai",
                "P9.3_r5ai",
            },
        )
        for nombre, (unidad, base, n, exclusivos) in esperados.items():
            with self.subTest(escenario=nombre):
                self.assertEqual(
                    resumen[nombre],
                    {
                        "unidad": unidad,
                        "base": base,
                        "candidatos": n,
                        "no_candidatos": base - n,
                    },
                )
                self.assertEqual(motivos[nombre]["exclusivo"].tolist(), exclusivos)
                vista = vistas[nombre]
                self.assertTrue(vista.index.is_unique)
                self.assertEqual(len(vista), base)
                self.assertEqual(int(vista["candidato_provisional"].sum()), n)
                self.assertTrue(
                    vista["motivo_exclusivo"]
                    .isna()
                    .equals(vista["candidato_provisional"])
                )
        ids = self.c2a["p4_ids_r5r"]["ID candidatos únicos"]
        self.assertEqual(
            (ids["P4_cortes"], ids["P4_pares"], ids["P4_panel"]), (3467, 3196, 140)
        )
        for nombre, (_, _, candidatos, _) in esperados.items():
            if nombre.startswith("P10"):
                vista = vistas[nombre]
                self.assertEqual(
                    int(
                        (
                            vista["candidato_provisional"]
                            & vista["exencion_2023"].eq("desconocida")
                        ).sum()
                    ),
                    candidatos,
                )

    def test_p1_p5_r5w_cobertura_alineacion_y_sensibilidad(self):
        resumen, motivos, vistas = (
            self.c2a[k] for k in ("resumen_r5r", "motivos_r5r", "vistas_r5r")
        )
        expected = {
            "P1_contexto_r5w": (28_329, 22_692, [4254, 776, 607, 0, 0, 0, 0, 0, 0]),
            "P5_pares_observados_r5w": (28_329, 21_759, [5459, 1111]),
            "P5_contexto_r5w": (
                28_329,
                21_581,
                [4254, 776, 607, 0, 0, 0, 0, 0, 0, 1111, 0, 0],
            ),
        }
        for name, (base, eligible, reasons) in expected.items():
            with self.subTest(escenario=name):
                self.assertEqual(resumen[name]["base"], base)
                self.assertEqual(resumen[name]["candidatos"], eligible)
                self.assertEqual(motivos[name]["exclusivo"].tolist(), reasons)
                self.assertEqual(sum(reasons) + eligible, base)
                self.assertTrue(vistas[name].index.is_unique)
        for name, values in (
            ("P1_contexto_r5w", (20488, 19134, 18279)),
            ("P5_contexto_r5w", (19408, 18183, 17367)),
        ):
            self.assertEqual(
                tuple(int(vistas[name][f"minimo_{k}"].sum()) for k in (10, 20, 30)),
                values,
            )
        pares = self.c2a["p5_pares_r5w"]
        self.assertTrue(pares.index.is_unique)
        self.assertEqual(len(pares), 21_759)
        self.assertEqual(
            list(pares.index),
            list(
                vistas["P5_pares_observados_r5w"].query("candidato_provisional").index
            ),
        )

    def test_sensibilidad_r5w_no_descarta_grupos_pequenos(self):
        pd = self.c2a["pd"]
        area, eui, tipo, year, norm = (
            self.c2a[k] for k in ("area", "eui", "tipo", "anio", "normalizada")
        )
        rows = pd.DataFrame(
            {
                area: [50000] * 9 + [50001] * 10,
                tipo: ["Office"] * 19,
                year: [2022] * 19,
                eui: [1] * 18 + [999999],
                norm: [2] * 19,
            }
        )
        rows.index.name = "Row_ID"
        mask = pd.Series([True] * 19, index=rows.index)
        result = self.c2a["sensibilidad_pares_r5w"](rows, mask)
        self.assertEqual(len(result), 19)
        self.assertEqual(int(result["minimo_10"].sum()), 10)
        self.assertEqual(int(result["minimo_20"].sum()), 0)
        self.assertFalse(bool(result.loc[0, "minimo_10"]))
        self.assertTrue(bool(result.loc[18, "minimo_10"]))

    def test_p6_contexto_coberturas_motivos_y_coordenadas(self):
        env = self.c2a
        resumen, motivos, vistas = (
            env[k] for k in ("resumen_r5r", "motivos_r5r", "vistas_r5r")
        )
        casos = {
            "P6.3_contexto_r5ac": (22_514, [308, 5_329, 178, 0, 0, 0, 0, 0]),
            "P6.6_contexto_r5ac": (21_533, [308, 6_485, 3, 0, 0, 0, 0, 0]),
            "P6.9_contexto_r5ac": (21_531, [308, 6_490, 0, 0, 0, 0, 0, 0]),
        }
        tabla = env["p6_filas_r5ac"]
        self.assertEqual(len(tabla), 28_329)
        comunidad = tabla["Community Area"]
        self.assertEqual((int(comunidad.isna().sum()), comunidad.nunique()), (308, 157))
        self.assertEqual(comunidad.str.upper().nunique(), 80)
        coords = env["p6_conteos_coordenadas_r5ac"]
        self.assertEqual(coords["universo"].tolist(), [28_314, 0, 15])
        for nombre, (n, exclusivos) in casos.items():
            with self.subTest(escenario=nombre):
                self.assertEqual(resumen[nombre]["unidad"], "propiedad-a\u00f1o")
                self.assertEqual(resumen[nombre]["base"], 28_329)
                self.assertEqual(resumen[nombre]["candidatos"], n)
                self.assertEqual(resumen[nombre]["no_candidatos"], 28_329 - n)
                self.assertEqual(motivos[nombre]["exclusivo"].tolist(), exclusivos)
                self.assertEqual(sum(exclusivos), 28_329 - n)
                vista = vistas[nombre]
                self.assertTrue(vista.index.is_unique)
                self.assertEqual(len(vista), 28_329)
                self.assertTrue(
                    vista["motivo_exclusivo"]
                    .isna()
                    .equals(vista["candidato_provisional"])
                )
                self.assertEqual(coords[nombre].tolist(), [n - 7, 0, 7])
                self.assertEqual(int(vista["candidato_provisional"].sum()), n)
        for tabla_agrupada in env["p6_distribuciones_r5ac"].values():
            self.assertEqual(int(tabla_agrupada["base"].sum()), 28_329)
            for nombre, (n, _) in casos.items():
                self.assertEqual(int(tabla_agrupada[nombre].sum()), n)

    def test_p6_sintetico_ceros_literales_y_coordenadas_no_validan_area(self):
        env = self.c2a
        pd = env["pd"]
        area, uso, eui, gei, intensidad = (
            env[k] for k in ("area", "tipo", "eui", "ghg", "intensidad_gei")
        )
        valores = pd.array([0, 1, 2, 1, None, 1, 1, 1, 1, -1], dtype="Float64")
        tabla = pd.DataFrame(
            {
                "Community Area": pd.array(
                    [
                        "LOOP",
                        "Loop",
                        "LOOP",
                        None,
                        "LOOP",
                        "LOOP",
                        "LOOP",
                        "LOOP",
                        "LOOP",
                        "LOOP",
                    ],
                    dtype="string",
                ),
                uso: pd.array(
                    [
                        "Office",
                        "Office",
                        "Office",
                        "Office",
                        "Office",
                        None,
                        "Not Available",
                        "Office",
                        "Office",
                        "Office",
                    ],
                    dtype="string",
                ),
                area: pd.array(
                    [10, 10, 10, 10, 10, 10, 10, 0, -1, 10], dtype="Float64"
                ),
                eui: valores,
                gei: valores.copy(),
                intensidad: valores.copy(),
                "Latitude": pd.array(
                    [41, None, 41, 41, 41, 41, 41, 41, 41, 41], dtype="Float64"
                ),
                "Longitude": pd.array(
                    [-87, None, None, -87, -87, -87, -87, -87, -87, -87],
                    dtype="Float64",
                ),
            }
        )
        before = tabla.copy(deep=True)
        for magnitud in (eui, gei, intensidad):
            candidato, motivos = env["condiciones_p6_r5ac"](tabla, magnitud)
            self.assertEqual(candidato.tolist(), [True, True, True] + [False] * 7)
            pendiente = ~candidato
            exclusivos = []
            for bruto in motivos.values():
                primero = bruto.fillna(False) & pendiente
                exclusivos.append(int(primero.sum()))
                pendiente &= ~primero
            self.assertFalse(bool(pendiente.any()))
            self.assertEqual(sum(exclusivos), 7)
        estados = env["coordenadas_p6_r5ac"](tabla)
        self.assertEqual(
            estados.iloc[:3].tolist(),
            ["par observado", "ambas ausentes", "par incompleto"],
        )
        self.assertNotIn("validada", " ".join(estados.tolist()))
        self.assertEqual(tabla.loc[:1, "Community Area"].tolist(), ["LOOP", "Loop"])
        pd.testing.assert_frame_equal(tabla, before)

    def test_r5ai_registro_mixto_unidades_indices_y_particiones(self):
        env = self.c2a
        resumen, vistas, motivos = (
            env[k] for k in ("resumen_r5r", "vistas_r5r", "motivos_r5r")
        )
        self.assertEqual(
            Counter(v["unidad"] for v in resumen.values()),
            {"propiedad-año": 19, "ID × ventana": 2, "ID": 4},
        )
        self.assertEqual(len(resumen), 25)
        row_index = env["datos"].set_index("Row_ID").index
        estructura = env["estructura"]
        pd = env["pd"]
        ventanas = env["p4_ventanas_r5r"]
        piezas = [
            estructura.loc[estructura[list(w)].any(axis=1), w[0]] for w in ventanas
        ]
        par_index = pd.concat(
            piezas, keys=ventanas, names=["desde", "hasta", "ID"]
        ).index
        for nombre, r in resumen.items():
            with self.subTest(escenario=nombre):
                v = vistas[nombre]
                self.assertTrue(v.index.is_unique)
                self.assertEqual(len(v), r["base"])
                self.assertEqual(r["candidatos"] + r["no_candidatos"], r["base"])
                self.assertEqual(
                    int(motivos[nombre]["exclusivo"].sum()), r["no_candidatos"]
                )
                self.assertTrue(
                    v["motivo_exclusivo"].isna().equals(v["candidato_provisional"])
                )
                if r["unidad"] == "propiedad-año":
                    self.assertEqual(r["base"], 28_329)
                    self.assertTrue(v.index.equals(row_index))
                elif r["unidad"] == "ID × ventana":
                    self.assertEqual(r["base"], 28_686)
                    self.assertTrue(v.index.equals(par_index))
                elif nombre.startswith("P4_panel"):
                    self.assertEqual(r["base"], 3_852)
                    self.assertTrue(v.index.equals(estructura.index))
                else:
                    periodos = (
                        env["p10_extremos"]
                        if nombre == "P10_extremos"
                        else env["p10_seis_anios"]
                    )
                    indice = estructura.index[estructura[periodos].any(axis=1)]
                    self.assertTrue(v.index.equals(indice))
        for registro in (
            "p9_resumen_id_r5ai",
            "p9_vistas_id_r5ai",
            "p9_motivos_id_r5ai",
        ):
            self.assertEqual(set(env[registro]), {"P9.4_r5ai", "P9.6_r5ai"})
        self.assertTrue(set(env["p9_resumen_id_r5ai"]).isdisjoint(resumen))
        for nombre, n in (("P9.4_r5ai", 3241), ("P9.6_r5ai", 3183)):
            with self.subTest(escenario=nombre):
                r = env["p9_resumen_id_r5ai"][nombre]
                v = env["p9_vistas_id_r5ai"][nombre]
                self.assertEqual(
                    r,
                    {
                        "unidad": "ID",
                        "base": 3852,
                        "candidatos": n,
                        "no_candidatos": 3852 - n,
                    },
                )
                self.assertTrue(v.index.equals(estructura.index))
                self.assertTrue(v.index.is_unique)
                self.assertEqual(
                    int(env["p9_motivos_id_r5ai"][nombre]["exclusivo"].sum()), 3852 - n
                )
                self.assertTrue(
                    v["motivo_exclusivo"].isna().equals(v["candidato_provisional"])
                )
                desglose = env["p9_desglose_id_r5ai"][nombre]
                self.assertTrue(desglose["base_ID"].eq(3852).all())
                self.assertTrue(
                    (desglose["candidatos_con_fila"] + desglose["candidatos_sin_fila"])
                    .eq(n)
                    .all()
                )

    def test_r5ai_coberturas_y_diagnostico_p2(self):
        env = self.c2a
        r = env["resumen_r5r"]
        esperados = {
            "P2.1_r5ai": 28329,
            "P2.3_r5ai": 21710,
            "P3.1_r5ai": 19637,
            "P3.2_r5ai": 19500,
            "P3.6_r5ai": 18595,
            "P8.1_r5ai": 23297,
            "P8.4_r5ai": 21703,
            "P9.1_r5ai": 21714,
            "P9.3_r5ai": 21533,
        }
        for nombre, n in esperados.items():
            with self.subTest(escenario=nombre):
                self.assertEqual(r[nombre]["candidatos"], n)
                self.assertEqual(r[nombre]["base"], 28329)
        t = env["p2_completitud_r5ai"]
        self.assertTrue(t.groupby("campo")["base"].sum().eq(28329).all())
        self.assertTrue((t["presentes"] + t["ausentes"]).equals(t["base"]))
        antes = t[env["anio"]].lt(2018)
        self.assertTrue(
            t.loc[
                antes & t["campo"].isin(env["campos_2018"]), "antes_introduccion_2018"
            ].all()
        )
        self.assertFalse(t.loc[~antes, "antes_introduccion_2018"].any())
        exencion = env["datos"].loc[
            env["datos"][env["anio"]].eq(2023), "Exempt From Chicago Energy Rating"
        ]
        self.assertEqual(
            (int(exencion.isna().sum()), int(exencion.eq("true").sum())), (3085, 353)
        )
        self.assertTrue(env["p9_estado_anual_r5ai"].sum(axis=1).eq(3852).all())

    def test_r5ai_sintetico_faltantes_ceros_limites_y_temporalidad(self):
        env = self.c2a
        pd = env["pd"]
        tipo, area, eui, ghg, score, construccion, anio = (
            env[k]
            for k in ("tipo", "area", "eui", "ghg", "score", "construccion", "anio")
        )
        tabla = pd.DataFrame(
            {
                tipo: pd.array(
                    [
                        "Office",
                        "Office",
                        "Office",
                        "Office",
                        "Office",
                        "Office",
                        "Not Available",
                        "Office",
                        "Office",
                        "Office",
                    ],
                    dtype="string",
                ),
                area: pd.array(
                    [10, 10, 10, 10, 10, 0, 10, 10, 10, 10], dtype="Float64"
                ),
                score: pd.array(
                    [1, 100, 0, 101, None, 50, 50, 50, 50, 50], dtype="Int64"
                ),
                eui: pd.array([0, 1, 1, 1, 1, 1, 1, -1, 1, 1], dtype="Float64"),
                ghg: pd.array([0, 1, 1, 1, 1, 1, 1, 1, None, -1], dtype="Float64"),
                construccion: pd.array(
                    [2017, 2018, 2018, 2018, 2018, 2018, 2018, 2018, 0, 2024],
                    dtype="Int64",
                ),
                anio: pd.array(
                    [2017, 2018, 2018, 2018, 2018, 2018, 2018, 2018, 2023, 2023],
                    dtype="Int64",
                ),
            }
        )
        original = tabla.copy(deep=True)
        f = env["condiciones_fila_r5ai"]
        m, reasons = f(tabla, [score, eui], no_negativos=[eui], validar_score=True)
        self.assertEqual(
            m.tolist(), [True, True, False, False, False, True, True, False, True, True]
        )
        self.assertTrue(bool(reasons["score menor a 1"].iloc[2]))
        self.assertTrue(bool(reasons["score mayor a 100"].iloc[3]))
        self.assertTrue(bool(reasons[f"falta {score}"].iloc[4]))
        m, reasons = f(
            tabla, [tipo, area, eui, ghg], positivos=[area], no_negativos=[eui, ghg]
        )
        self.assertTrue(bool(m.iloc[0]))
        for i in (5, 6, 7, 8, 9):
            self.assertFalse(bool(m.iloc[i]))
        self.assertTrue(bool(reasons[f"falta {ghg}"].iloc[8]))
        self.assertTrue(bool(reasons[f"{ghg} negativo"].iloc[9]))
        m, reasons = f(tabla, [construccion, anio], validar_construccion=True)
        self.assertTrue(bool(m.iloc[0]) and bool(m.iloc[1]))
        self.assertFalse(bool(m.iloc[8]) or bool(m.iloc[9]))
        self.assertTrue(bool(reasons["año constructivo no positivo"].iloc[8]))
        self.assertTrue(bool(reasons["año constructivo posterior al reporte"].iloc[9]))
        matriz = pd.DataFrame(
            {
                2017: [True, True, False],
                2018: [True, False, False],
                2020: [False, True, True],
            }
        )
        self.assertEqual(
            env["algun_par_consecutivo_r5ai"](matriz).tolist(), [True, False, False]
        )
        pd.testing.assert_frame_equal(tabla, original)

    def test_r5ai_p9_dos_anios_y_pares_positivos_sinteticos(self):
        pd = self.c2a["pd"]
        valores = pd.DataFrame(
            {
                2017: pd.array([1, 1, 0, 1, None, -1], dtype="Float64"),
                2018: pd.array([1, None, 0, None, 3, 1], dtype="Float64"),
                2020: pd.array([None, 3, None, 2, None, 2], dtype="Float64"),
            }
        )
        dos_no_negativos = valores.ge(0).fillna(False).sum(axis=1).ge(2)
        par_positivo = self.c2a["algun_par_consecutivo_r5ai"](
            valores.gt(0).fillna(False)
        )
        self.assertEqual(
            dos_no_negativos.tolist(), [True, True, True, True, False, True]
        )
        self.assertEqual(
            par_positivo.tolist(), [True, False, False, False, False, False]
        )
        self.assertTrue(pd.isna(valores.loc[1, 2018]))
        self.assertEqual(valores.loc[2, 2017], 0)

    def test_c2c_persistencia_y_no_sobrescritura(self):
        import tempfile
        from pathlib import Path

        e = self.c2a
        tablas, escenarios = e["preparar_tablas_c2c"](
            e["datos"],
            e["original"],
            e["vistas_r5r"],
            e["resumen_r5r"],
            e["p9_vistas_id_r5ai"],
            e["p9_resumen_id_r5ai"],
        )
        self.assertEqual(tablas["maestro_propiedad_anio"].shape, (28329, 30))
        self.assertEqual(len(escenarios), 27)
        with tempfile.TemporaryDirectory() as tmp:
            db, manifest, info = e["guardar_c2c"](
                Path(tmp), tablas, escenarios, CSV_SHA, 197703
            )
            self.assertTrue(db.is_file() and manifest.is_file())
            self.assertEqual(
                info["criterios"]["estado"],
                "criterios_operativos_documentados_del_estudio",
            )
            self.assertEqual(
                json.loads(manifest.read_text(encoding="utf-8"))["criterios"]["estado"],
                info["criterios"]["estado"],
            )
            self.assertEqual(
                info["salidas"][db.name]["sha256"], sha256(db.read_bytes()).hexdigest()
            )
            before = sha256(db.read_bytes()).hexdigest()
            with self.assertRaises(FileExistsError):
                e["guardar_c2c"](Path(tmp), tablas, escenarios, CSV_SHA, 197703)
            self.assertEqual(sha256(db.read_bytes()).hexdigest(), before)


if __name__ == "__main__":
    unittest.main()
