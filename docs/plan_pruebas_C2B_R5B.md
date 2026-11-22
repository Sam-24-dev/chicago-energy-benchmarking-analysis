# C2B-R5B · Pruebas de integridad y cobertura

La [suite local](../tests/test_c2b_invariantes.py) separa los ejemplos sintéticos de la regresión con el CSV original. Comprueba A (campos observados) y B (controles técnicos) contra C2A; las alternativas C probadas son **escenarios**, no reglas de limpieza aprobadas.

## Cómo reproducir

Desde la raíz del repositorio, con Python 3.11 o posterior:

```bash
python -B -m unittest discover -s tests -p "test_c2b_invariantes.py" -v
python -B -m unittest discover -s tests -p "test_c2b_invariantes.py" -k EscenariosSinteticos
```

- **Sintéticas:** solo biblioteca estándar. No leen el repositorio de datos ni requieren pandas.
- **CSV original:** necesita pandas y el CSV auditado en `data/raw/Chicago_Energy_Benchmarking_20261119.csv`. No descarga nada; si falta el archivo, falla explícitamente. Usa las celdas 2, 4, 6, 8, 10, 14, 16 y 18 del [Notebook 02 integrado](../notebooks/02_limpieza_transformacion.ipynb). Verifica su SHA-256 con finales LF solo en memoria antes de ejecutar esas celdas, y fija la ruta del CSV en memoria. No ejecuta el notebook de Luis.
- Los cambios intencionales al Notebook 02 requieren volver a auditar sus celdas y revisar el hash esperado de la suite. No se normalizan ni escriben los notebooks, el CSV o sus resultados.

## Qué comprueba cada grupo

| Pregunta | Contrato sintético | Límite que la prueba no decide |
| --- | --- | --- |
| P1 | Tramos con extremo derecho incluido y sensibilidad al tamaño 10/20/30. | Tamaño mínimo, cortes finales y definición de atípico. |
| P2 | Distingue ausencia anterior a la introducción del campo, faltante en período, cero y uso desconocido. | Campos exigibles por estado, año y tipo; completitud no certifica fiabilidad. |
| P3 | ENERGY STAR acepta 1 y 100, no acepta 0 ni 101; no imputa ausencias ni confunde ceros de GEI/EUI con faltantes. | Muestra final, variables de ajuste y medidas de interés. |
| P4 | Separa cortes anuales, pares del mismo ID en años consecutivos y panel fijo. Distingue ausencia, cero y positividad de EUI. | No aplica variación de área del 10 % ni fija la elegibilidad de los pares. |
| P5 | Ambas EUI se observan en la misma propiedad-año; las dos proyecciones usan las mismas filas. Contrasta positividad con no negatividad. | No elige población de ranking, umbral de pares ni regla para cocientes. |
| P6 | Distingue etiquetas literales, variantes y vacíos, coordenadas presentes y ubicación corroborada; no intercambia GEI total e intensidad. | No valida geografía ni asigna etiquetas comunitarias. |
| P7 | Compara fuentes observadas, no negativas y al menos una positiva; uso e intensidad son adicionales. Los motivos brutos se pueden solapar, los exclusivos no. | No imputa ceros ni interpreta electricidad + gas como energía total. |
| P8 | Compara `0 < Year Built ≤ Data Year` y `1800 ≤ Year Built ≤ Data Year`. Separa cobertura energética y señal de campus. | No calcula edad, cohortes ni aprueba el límite de 1800 o el tratamiento de campus. |
| P9 | Separa cero de GEI y ausencia, varios años con información y pares consecutivos. | No infiere permanencia como gran emisor ni aplica una clasificación ABC. |
| P10 | Acepta fracciones entre 1 y 4, separa cero municipal de desempeño y exención desconocida de `false`. Distingue extremos de trayectorias. | No define mejora sostenida ni excluye por exención ausente. |

## Evidencia con el CSV original

- Verifica SHA-256, **28.329 filas × 30 columnas**, **197.703 ausencias**, orden de las filas y claves sin pérdida ni duplicados. Contrasta el texto original con `csv.reader`, comprueba las posiciones nulas y coteja las **20 conversiones** con valores esperados obtenidos mediante `Decimal` (la comparación de flotantes admite error relativo de representación de hasta `1e-14`).
- Contrasta la [matriz principal A/B de P1–P10](matriz_cobertura_preguntas_C2.md) y comprueba las particiones de la matriz anual, paneles y escenarios de apoyo: **A + sin información = base** y **B + alertas técnicas de A = A**. El denominador principal de P10 es ID emparejado, no propiedad-año.
- Conserva **5.257 R1 + 1.362 R2 + 15 R3 = 6.634 marcas diagnósticas** dentro de las 28.329 filas. Ninguna alerta se usa para excluir globalmente.
- P7 comprueba A/B con el CSV real; la atribución de motivos y sus solapamientos se prueba con datos sintéticos. Los recuentos reales de motivos siguen documentados en el [piloto R2/R2A](piloto_elegibilidad_C2B_R2.md).

## Resultado local y siguiente paso

| Ejecución | PASS | FAIL |
| --- | ---: | ---: |
| Ejemplos sintéticos | 11 | 0 |
| Regresión con el CSV original | 7 | 0 |
| **Total de la suite** | **18** | **0** |

Entorno observado: Python 3.11.9, pandas 3.0.3. Sin instalaciones ni archivos de datos derivados. Los casos sintéticos documentan resultados esperados; no prueban una implementación de reglas C. La regresión cubre los recuentos de referencia y controles indicados, no reproduce todos los pilotos ni certifica por sí sola los campos de la fuente.

Siguiente checkpoint: revisar la suite y acordar reglas C por pregunta, con sus denominadores y motivos. Solo después conectar las reglas aprobadas a las comprobaciones. El mínimo de 20 edificios y la tolerancia de superficie del 10 % siguen pendientes de confirmación específica.
