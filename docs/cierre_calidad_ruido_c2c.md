# Cierre de calidad: ausencias, alertas y ruido acotado

## Resultado y alcance

No existe un ?nico porcentaje de ruido para todas las preguntas sin acordar qu? valores y operaciones son v?lidos. Como criterio **operativo acotado**, para an?lisis que interpretan los cinco campos energ?ticos como consumos no negativos, los valores observados negativos no son utilizables como consumos brutos sin aclaraci?n de la fuente. Esta condici?n no demuestra que los datos de origen sean errores ni autoriza reemplazarlos o eliminar la fila. Es una propuesta para la entrega, pendiente de ratificaci?n.

En los cinco campos hay **18 valores negativos de 56.312 valores observados (0,0320 %)**, distribuidos en **11 de 28.329 propiedades-a?o (0,0388 %)**. Los denominadores son distintos; no se deben sumar porcentajes ni extrapolar este resultado al dataset completo. Nueve negativos corresponden a vapor distrital, ocho a agua helada distrital y uno a gas; los cinco campos pueden solaparse en una misma fila. Electricidad y otros combustibles no tienen negativos observados. Los ceros no son faltantes y no se consideran inv?lidos autom?ticamente.

## Distinciones necesarias

| Categor?a | Numerador / denominador | Interpretaci?n |
|---|---:|---|
| Ausencias, 30 variables originales | 197.703 / 849.870 celdas = 23,2627 % | Falta de informaci?n, no porcentaje global de ruido ni prueba de incumplimiento. |
| Alertas secuenciales R1?R3 | 6.634 / 28.329 filas = 23,42 % | 5.257 R1, 1.362 R2 y 15 R3; alertas diagn?sticas, no errores ni exclusiones globales. Fuente: `auditoria_fuente_y_exploracion.md`. |
| P7: no candidatos al escenario de dos combustibles | 6.957 / 28.329 filas | No satisfacen esa definici?n exploratoria, no son necesariamente inutilizables para otras preguntas. |
| Ruido acotado: negativos en cinco campos | 18 / 56.312 valores observados | Valores no utilizables como consumos brutos no negativos bajo la regla expl?cita; requiere revisi?n contextual. |
| Filas con al menos un negativo | 11 / 28.329 filas | Uni?n de alertas por campo; no equivale a 11 filas globalmente in?tiles. |

Los criterios por pregunta, exenciones desconocidas, campos no aplicables, ceros, extremos v?lidos y el riesgo geogr?fico de 2023 deben conservarse diferenciados. Se preservan las 28.329 filas; no se cambian el CSV ni el SQLite compartido con Mat?as.

## Reproducci?n de la regla acotada

Usar el SQLite C2C verificado y abrirlo en modo solo lectura. La consulta distingue campos y uni?n de filas; los valores NULL quedan fuera de `COUNT(campo)` y no se convierten en cero.

```python
import sqlite3
from pathlib import Path

ruta = Path("data/processed/c2c_final/chicago_c2c.sqlite3").resolve()
campos = [
    "Electricity Use (kBtu)", "Natural Gas Use (kBtu)",
    "District Steam Use (kBtu)", "District Chilled Water Use (kBtu)",
    "All Other Fuel Use (kBtu)",
]
with sqlite3.connect(ruta.as_uri() + "?mode=ro&immutable=1", uri=True) as con:
    observados = negativos = 0
    for campo in campos:
        n, malos = con.execute(
            f'SELECT COUNT("{campo}"), '
            f'SUM(CASE WHEN "{campo}" < 0 THEN 1 ELSE 0 END) '
            'FROM maestro_propiedad_anio'
        ).fetchone()
        print(campo, n, malos)
        observados += n
        negativos += malos
    condicion = " OR ".join(f'"{campo}" < 0' for campo in campos)
    filas = con.execute(
        f"SELECT COUNT(*) FROM maestro_propiedad_anio WHERE {condicion}"
    ).fetchone()[0]
    print("valores negativos / observados:", negativos, observados)
    print("filas con alg?n negativo:", filas, "/ 28329")
```

Resultado esperado: `18 56312` y `11 / 28329`. SHA-256 del CSV original: `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4`. Esta reproducci?n no modifica ni exporta datos.

## Inventario y pendientes de entrega

- Notebook 01, Notebook 02 C2C, preguntas P1?P10, an?lisis y figuras existen localmente; el Notebook 03 y su finalizaci?n pertenecen a Mat?as.
- **M1?M5:** PR #4 independiente; no se asume su integraci?n en C2C, SQLite ni Notebook 03. El l?mite M5 requiere resolver la precisi?n antes de afirmar una exclusi?n exacta de toda variaci?n superior al 10 %.
- P8, perfiles de mejora sostenida P10 y pruebas anal?ticas de C3 permanecen pendientes; Mat?as trabaja en ellos.
- El PDF oficial `Proyecto 1P.pdf` no se encontr? en las b?squedas locales efectuadas; la r?brica completa, incluidos faceted plots y heatmaps, requiere cotejo con el documento oficial.
- Diapositivas y exposici?n de los tres integrantes: preparaci?n pendiente; Luis asumir? las diapositivas despu?s de disponer de resultados finales.
- No se cambian los archivos congelados que utiliza Mat?as ni se crean diapositivas en este checkpoint.
