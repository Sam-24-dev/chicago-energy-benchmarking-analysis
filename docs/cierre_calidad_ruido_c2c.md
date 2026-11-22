# Cierre de calidad: ausencias, alertas y ruido acotado

## Resultado y alcance

No existe un único porcentaje de ruido para todas las preguntas sin acordar qué valores y operaciones son válidos. Como criterio **operativo acotado**, para análisis que interpretan los cinco campos energéticos como consumos no negativos, los valores observados negativos no son utilizables como consumos brutos sin aclaración de la fuente. Esta condición no demuestra que los datos de origen sean errores ni autoriza reemplazarlos o eliminar la fila. Es una propuesta para la entrega, pendiente de ratificación.

En los cinco campos hay **18 valores negativos de 56.312 valores observados (0,0320 %)**, distribuidos en **11 de 28.329 propiedades-año (0,0388 %)**. Los denominadores son distintos; no se deben sumar porcentajes ni extrapolar este resultado al dataset completo. Nueve negativos corresponden a vapor distrital, ocho a agua helada distrital y uno a gas; los cinco campos pueden solaparse en una misma fila. Electricidad y otros combustibles no tienen negativos observados. Los ceros no son faltantes y no se consideran inválidos automáticamente.

## Distinciones necesarias

| Categoría | Numerador / denominador | Interpretación |
|---|---:|---|
| Ausencias, 30 variables originales | 197.703 / 849.870 celdas = 23,2627 % | Falta de información, no porcentaje global de ruido ni prueba de incumplimiento. |
| Alertas secuenciales R1–R3 | 6.634 / 28.329 filas = 23,42 % | 5.257 R1, 1.362 R2 y 15 R3; alertas diagnósticas, no errores ni exclusiones globales. Fuente: `auditoria_fuente_y_exploracion.md`. |
| P7: no candidatos al escenario de dos combustibles | 6.957 / 28.329 filas | No satisfacen esa definición exploratoria, no son necesariamente inutilizables para otras preguntas. |
| Ruido acotado: negativos en cinco campos | 18 / 56.312 valores observados | Valores no utilizables como consumos brutos no negativos bajo la regla explícita; requiere revisión contextual. |
| Filas con al menos un negativo | 11 / 28.329 filas | Unión de alertas por campo; no equivale a 11 filas globalmente inútiles. |

Los criterios por pregunta, exenciones desconocidas, campos no aplicables, ceros, extremos válidos y el riesgo geográfico de 2023 deben conservarse diferenciados. Se preservan las 28.329 filas; no se cambian el CSV ni el SQLite compartido con Matías.

## Reproducción de la regla acotada

Usar el SQLite C2C verificado y abrirlo en modo solo lectura. La consulta distingue campos y unión de filas; los valores NULL quedan fuera de `COUNT(campo)` y no se convierten en cero.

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
    print("filas con algún negativo:", filas, "/ 28329")
```

Resultado esperado: `18 56312` y `11 / 28329`. SHA-256 del CSV original: `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4`. Esta reproducción no modifica ni exporta datos.

## Inventario y pendientes de entrega

- Notebook 01, Notebook 02 C2C, preguntas P1–P10, análisis y figuras existen localmente; el Notebook 03 y su finalización pertenecen a Matías.
- **M1–M5:** PR #4 independiente; no se asume su integración en C2C, SQLite ni Notebook 03. El límite M5 requiere resolver la precisión antes de afirmar una exclusión exacta de toda variación superior al 10 %.
- Notebook 03 incluye ampliaciones P8 y P10, gráficos facetados y pruebas C3 focalizadas; sus criterios operativos siguen pendientes de ratificación.
- El equipo informa que revisó el PDF oficial `Proyecto 1P.pdf`; esa revisión no se verificó independientemente en este checkpoint.
- Matías prepara las diapositivas y Luis corrige M5; la exposición de los tres integrantes queda por preparar.
- No se modifican los archivos congelados usados por Matías ni se crean diapositivas en este checkpoint.
