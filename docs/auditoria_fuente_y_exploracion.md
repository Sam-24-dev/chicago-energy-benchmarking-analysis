# Auditoría B1 de la fuente y la exploración

**Resultado:** la copia del CSV coincide con el SHA-256 de referencia y se reprodujeron las cifras principales del notebook de **Matías**. Las alertas sirven para investigar cobertura y consistencia; no autorizan la eliminación de filas. No se ejecutó el notebook ni se modificaron los originales.

## Archivos y método

| Copia local | Bytes | SHA-256 |
| --- | ---: | --- |
| `data/raw/Chicago_Energy_Benchmarking_20261119.csv` | 7.948.869 | `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4` (coincide con la referencia) |
| `data/incoming/Exploracion_dataset.ipynb` | 180.478 | `811154a703df99bf991b6ed56fd644bb6df3645d1355e1105cfcb48920e48721` (huella local, sin referencia externa) |

`Get-FileHash -Algorithm SHA256` al inicio y al cierre; lectura UTF-8 estricta y `csv.reader(strict=True)` para contar registros de 30 campos, no líneas físicas. Con Python 3.11.9 y pandas 3.0.3, se leyó el CSV como texto (`dtype="string"`), se contrastaron los vacíos con el lector estándar y se recalcularon las máscaras y alertas en memoria. Se comprobó el patrón de miles y decimales por columna antes de convertir, sin coerción ni relleno de ausencias. La validación estructural del notebook se hizo con `nbformat` 5.10.4 en Python 3.14, sin guardar ni ejecutar celdas.

## Qué se reprodujo

- **CSV:** 28.329 × 30; 197.703 celdas vacías de 849.870 (**23,2627 %**); ninguna fila completa. No hay filas completas duplicadas, duplicados por `(ID, Data Year)` ni duplicados de `Row_ID`. Las 13 columnas de magnitudes de la celda 12 y las dos coordenadas se interpretaron sin nuevos faltantes, según el [contrato](contrato_datos.md).
- **Cobertura 2014–2023, en orden:** 243, 1.521, 2.717, 2.797, 3.430, 3.438, 3.582, 3.550, 3.613 y 3.438 registros. Estados observados: `Submitted` 17.572, `Submitted Data` 5.621, `Not Submitted` 3.867, `Exempt` 957 y `Not Covered 2024` 312. No equiparar estados sin confirmar significado y período.
- **Notebook:** Jupyter 4.0 válido; **19 celdas** (9 de código, 10 Markdown). Las celdas 3–10 cubren carga, tipos, ausencias y duplicados; 12–16, conversiones y clasificación por año, estado y tipo; 18–19, alertas e interpretación. Son fortalezas la separación del original mediante una copia en memoria, los denominadores visibles y el desglose de la cobertura.
- **Portabilidad:** los contadores guardados crecen de 10 a 28, con saltos. La lectura estática no detectó variables analíticas sin definición previa, pero los contadores no prueban una ejecución limpia. La celda 3 espera el CSV por nombre en el directorio de trabajo. Importa pandas, NumPy, Matplotlib y Seaborn; Matplotlib se usa y no está en `requirements.txt`; NumPy y Seaborn no se usan en las celdas. No se detectaron escrituras, accesos de red ni credenciales en el código visible. La copia contiene metadatos de Colab y dos gráficos PNG incrustados; revisar y retirar salidas innecesarias solo en la futura copia de integración.

## Veredicto sobre las reglas de «ruido»

Las reglas de la celda 14 son sucesivas y mutuamente excluyentes. Se reprodujeron **6.634 marcadas (23,42 %)** y **21.695 no marcadas**, no necesariamente elegibles para todas las preguntas.

| Regla | Evidencia | Interpretación |
| --- | --- | --- |
| R1 · 5.257 | Faltan los cuatro consumos seleccionados, Site EUI y emisiones. No incluye otros combustibles, aunque en estas filas ese campo también está vacío. | No aptas para métricas que requieren esos valores; sí pueden informar cobertura, estado o ubicación. |
| R2 · 1.362 | Fuera de R1, falta al menos uno entre área, tipo, Site EUI y emisiones. Faltan emisiones en 1.358 casos; en **982** son el único campo clave ausente y Site EUI es positivo. | Separar elegibilidad energética de elegibilidad para emisiones; no descartar por un campo irrelevante para la pregunta. |
| R3 · 15 | Fuera de R1/R2: 10 por consumos negativos, 4 por Site EUI ≤ 0,5 y 1 por superficie < 5.000 pies², sin solapamientos. Emisiones ≤ 0 y tipo `Not Available` aparecen en 1 y 6 filas del total, pero no añaden R3 porque ya quedan en reglas anteriores. | Revisar unidades, signo, cobertura y significado del cero con la fuente. Los umbrales y el tipo desconocido ameritan una decisión del equipo, no una etiqueta de valor «imposible». |

**2019:** 2.243/3.438 (65,24 %): 1.188 R1, 1.054 R2 y 1 R3. Los 1.080 `Not Submitted` y 80 `Exempt` caen en R1; los 1.054 R2 son `Submitted` y 1.051 carecen de emisiones. El pico se explica en el recuento por la composición de estados y los campos ausentes, no por R3. La causa de origen de esas ausencias no está demostrada. Por tipo se confirmó que las 4.254 filas sin tipo y las 327 etiquetadas `Residential` quedaron marcadas bajo estas reglas; no es una evaluación de la validez de esas propiedades.

## Alertas: qué significan y qué falta comprobar

- **Áreas comunitarias.** Son 157 etiquetas originales y 80 al convertir a mayúsculas, no «80 reales» como dice la última celda. `LAKEVIEW` (3 filas) frente a `LAKE VIEW`, y `O'HARE` (7) frente a `OHARE`, son variantes candidatas: en cada par se observó al menos un mismo `ID` en ambas grafías. Además hay una fila `OUTSIDE CHICAGO, IN BEDFORD PARK`. Consolidar esas dos variantes y separar la etiqueta exterior daría 77 etiquetas; falta validar el cruce con la nomenclatura y geometría oficiales antes de usarlo en mapas.
- **EUI.** Se reprodujeron **2.368/22.692** razones fuera de [0,90; 1,10] (2.346 por debajo y 22 por encima). La razón es `(suma de los cinco consumos disponibles / área bruta) / Site EUI reportada`. Todos los casos evaluados tienen área y EUI positivas, pero ninguno tiene los cinco consumos observados: por ejemplo, faltan otros combustibles en 22.610. El numerador puede ser parcial. 2.333 alertas se concentran en 2020–2022; investigar cobertura por año, alcance de los consumos y definiciones o redondeo de la fuente. Eso no confirma errores en 2.368 filas.
- **Formato y anomalías.** Hay 104 códigos postales informados que no son exactamente cinco dígitos y dos variantes no ASCII en tipo (un espacio no separable y `Commerce de détail`); no son errores numéricos. Los 28.314 pares presentes coinciden con `Location` a tolerancia absoluta de 10⁻⁷ grados; dos quedan fuera de la caja aproximada del notebook, no necesariamente fuera del límite municipal. Se confirmaron cuatro años de construcción anteriores a 1850 y ninguno posterior al año de referencia. Entre las 21.695 filas no marcadas, 856 Site EUI y 1.330 emisiones superan `Q3 + 3 × IQR`; son extremos estadísticos, no descartes.

## Antes de integrar o limpiar

1. Con Matías, preparar una copia portátil en una rama independiente, preservar su autoría y documentar el acceso al CSV exacto y las dependencias efectivas. Revisar salidas y metadatos, y validar una ejecución completa en un runtime nuevo según la [guía de integración](integracion_colab.md).
2. Acordar **por pregunta** los campos indispensables, los estados elegibles, el significado de faltante/no aplicable y si se anotan o excluyen valores cuestionables. Comparar muestras y denominadores antes y después; registrar toda decisión en la [bitácora metodológica](decisiones_metodologicas.md).
3. Confirmar procedencia pendiente, cruce oficial de áreas y comparabilidad de consumos con Site EUI. No imputar, reclasificar ni eliminar registros en B1.
