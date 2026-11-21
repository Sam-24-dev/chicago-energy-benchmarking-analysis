# Matriz de cobertura de preguntas — C2A-R3

Los escenarios se contrastaron con las [diez preguntas definitivas](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/blob/b8f616789dd9217dc9475fe1aa749651eea1dd02/docs/preguntas_de_negocio.md) de `origin/main:docs/preguntas_de_negocio.md` (PR #3). La matriz documenta cobertura, no fija muestras ni aprueba reglas.

Reproducible en el [notebook](../notebooks/02_limpieza_transformacion.ipynb), con el CSV de [C1](contrato_datos.md) verificado por SHA-256. Sin recodificar estados, imputar, excluir filas, crear métricas científicas adicionales ni implementar las cinco propuestas de Luis.

## Cómo leer los recuentos

- **A · Presencia estructural:** todos los campos explícitos del escenario están observados. `Sin información` = base − A; para un panel incluye tanto la falta de fila como la falta de valor. Cobertura = A ÷ base. Los ceros observados cuentan; los vacíos no son ceros, ruido ni errores.
- **B · Consistencia técnica básica:** subconjunto de A que pasa los chequeos correspondientes: magnitudes no negativas, área positiva, año de construcción positivo y no posterior al año de referencia, ENERGY STAR de 1 a 100 y Chicago Energy Rating de 0 a 4. Los escenarios complementarios declaran sus controles adicionales; en P10, pasar el rango 0–4 no convierte un cero en desempeño. Pasar B no certifica exactitud, fiabilidad ni ausencia de alertas de C1. El notebook conserva los recuentos de alertas aparte.
- **C · Elegibilidad final:** **pendiente para P1–P10**. Ni A ni B aplican un filtro; ninguno depende de R1/R2/R3. Una fila con alerta no se modifica y la clasificación diagnóstica de C1 permanece intacta.

**Abreviaturas:** ID = `ID`; año = `Data Year` (año al que se refieren los datos); área = superficie bruta (pies²); tipo = `Primary Property Type`; estado = `Reporting Status`; GEI total = `Total GHG Emissions (Metric Tons CO2e)`; intensidad de GEI = `GHG Intensity (kg CO2e/sq ft)`. Site EUI y Site EUI normalizada están en kBtu/pie². El escenario P7 usa electricidad, gas natural, vapor distrital, agua helada distrital y otros combustibles, medidos en kBtu.

## Matriz principal

| P | Objetivo y campos del escenario | Período y unidad del denominador | Base | A observadas | Sin información | Cobertura A | B sin alerta |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| P1 | Detectar consumo atípico frente a pares. ID, año, tipo, área y Site EUI como referencia provisional; confirmar si la pregunta usa consumo absoluto. | 2014–2023; propiedad-año | 28.329 | 22.692 | 5.637 | 80,10 % | 22.692 |
| P2 | Medir completitud y estudiar confiabilidad de reportes. ID, año y estado; conteo complementario de área, tipo, Site EUI y GEI, sin aprobar un checklist. | 2014–2023; propiedad-año | 28.329 | 28.329 | 0 | 100,00 % | 28.329 |
| P3 | Contrastar ENERGY STAR con consumo y emisiones. `ENERGY STAR Score`, Site EUI y GEI juntos como escenario provisional; electricidad y gas se cuentan por separado abajo. | 2014–2023; propiedad-año | 28.329 | 18.595 | 9.734 | 65,64 % | 18.595 |
| P4 | Contrastar evolución anual y panel de las mismas propiedades. ID, año y Site EUI; cortes anuales, panel fijo completo y pares consecutivos tienen denominadores distintos. | 2014–2023; propiedad-año | 28.329 | 22.870 | 5.459 | 80,73 % | 22.870 |
| P5 | Medir cobertura pareada para estudiar normalización climática. Site EUI y Weather Normalized Site EUI en la misma fila; uso y superficie se agregan en el escenario comparable de abajo. | 2014–2023; propiedad-año | 28.329 | 21.759 | 6.570 | 76,81 % | 21.759 |
| P6 | Comparar intensidad y emisiones por área comunitaria. `Community Area`, Site EUI y GEI; coordenadas no son requisito de este conteo por etiqueta. | 2014–2023; propiedad-año | 28.329 | 21.532 | 6.797 | 76,01 % | 21.532 |
| P7 | Estudiar composición de combustibles y emisiones. Copresencia de los cinco consumos del contrato y GEI total; no se suman. Los escenarios de dos fuentes se muestran abajo. | 2014–2023; propiedad-año | 28.329 | 0 | 28.329 | 0,00 % | 0 |
| P8 | Relacionar antigüedad y tamaño con intensidad energética y de emisiones dentro de cada uso. Para conservar la comparación con R1: `Year Built`, año, tipo, área, Site EUI y GEI total; la variante con intensidad de GEI está abajo. | 2014–2023; propiedad-año | 28.329 | 21.705 | 6.624 | 76,62 % | 21.705 |
| P9 | Estudiar concentración anual (ID, año y GEI total), composición por tipo y área, y permanencia de los grandes emisores. Este recuento solo cubre el insumo de concentración. | 2014–2023; propiedad-año | 28.329 | 21.714 | 6.615 | 76,65 % | 21.714 |
| P10 | Estudiar cambio de estrellas y perfiles de mejora sostenida. Esta fila cuenta `Chicago Energy Rating` en ambos extremos, incluido el cero de reporte; el detalle separa calificaciones de desempeño y cobertura de seis años. | 2018 ↔ 2023; ID con fila en 2018 o 2023 | 3.745 | 2.727 | 1.018 | 72,82 % | 2.727 |

## Ceros, ausencias, comparabilidad y decisiones por aprobar

| P | Tratamiento provisional | Restricción o riesgo pendiente de revisión |
| --- | --- | --- |
| P1 | Conservar ceros de Site EUI; una ausencia de área, tipo o medida deja incompleto el escenario. | Aprobar métrica, estratos de año/tipo/tamaño y criterio de atípico; el reporte disponible puede sesgar los pares. |
| P2 | Conservar todos los estados; un estado informado no garantiza mediciones presentes ni fiables. | Acordar qué campos son obligatorios y cómo distinguir exenciones, estados de reporte y cambios de esquema. |
| P3 | Cero de energía o GEI queda observado; un puntaje ausente no se convierte en cero. El rango técnico de ENERGY STAR es 1–100. | Acordar medidas de consumo y GEI, población con puntaje y ajuste por uso/tamaño; el puntaje faltante puede ser selectivo. |
| P4 | Cero de Site EUI queda observado; distinguir año sin fila de fila con métrica ausente. | Comparar los cortes con un panel común; acordar cómo complementar con pares o paneles más cortos y cómo informar cambios de composición y sesgo de supervivencia. |
| P5 | Cero observado en cualquiera de los dos campos permanece; si falta uno no hay par. | Calcular ambos rankings sobre exactamente el mismo conjunto por año, tipo y tamaño. Acordar estratos, tamaño mínimo y tratamiento de ceros; no confundir cobertura pareada con cambio de ranking. |
| P6 | Ceros observados se conservan; área ausente no se recodifica. Una etiqueta presente no valida ubicación. | Acordar cruce oficial de áreas, tratamiento de variantes, alcance geográfico y mínimos por grupo. |
| P7 | Un combustible vacío no es cero ni prueba que no se use; un cero informado sigue observado. | Acordar la canasta y el denominador. Electricidad + gas solo describe dos fuentes; sin observación no se puede afirmar que las demás no se usen. |
| P8 | Año de construcción ausente sigue ausente; año posterior al reportado o no positivo sería alerta técnica. Cero de EUI o GEI se conserva. | Separar edad potencialmente disponible de elegibilidad energética. `Year Built` puede ser una renovación integral; acordar cortes y reglas para campus antes de formar cohortes. |
| P9 | No convertir GEI ausente en cero; conservar ceros observados. Examinar disponibilidad por año. | Acordar el universo anual y la regla ABC, composición y continuidad. Ausencia de GEI no demuestra salida del grupo; tener GEI en varios años no demuestra pertenencia recurrente. |
| P10 | Cero estrellas señala falta de reporte o de información requerida; es distinto de una ausencia, de una exención y de una calificación de desempeño 1–4. | Acordar comparabilidad de criterios, tratamiento de exenciones y definición de mejora sostenida. El par de extremos no demuestra una trayectoria. |

## Detalle anual y emparejamientos

En el detalle anual se muestra **A (cobertura)**; la base es el total de filas propiedad-año del año indicado. El complemento es el número sin información. Para P10 no se usa el período anterior a la introducción de la calificación.

| Año | Base | P4: Site EUI | P9: GEI | P10: estrellas |
| --- | ---: | ---: | ---: | ---: |
| 2014 | 243 | 243 (100,00 %) | 240 (98,77 %) | — |
| 2015 | 1.521 | 1.521 (100,00 %) | 1.511 (99,34 %) | — |
| 2016 | 2.717 | 2.688 (98,93 %) | 2.673 (98,38 %) | — |
| 2017 | 2.797 | 2.761 (98,71 %) | 2.745 (98,14 %) | — |
| 2018 | 3.430 | 2.783 (81,14 %) | 2.769 (80,73 %) | 3.108 (90,61 %) |
| 2019 | 3.438 | 2.243 (65,24 %) | 1.199 (34,87 %) | 3.223 (93,75 %) |
| 2020 | 3.582 | 2.910 (81,24 %) | 2.896 (80,85 %) | 3.408 (95,14 %) |
| 2021 | 3.550 | 2.576 (72,56 %) | 2.559 (72,08 %) | 3.254 (91,66 %) |
| 2022 | 3.613 | 2.562 (70,91 %) | 2.550 (70,58 %) | 3.328 (92,11 %) |
| 2023 | 3.438 | 2.583 (75,13 %) | 2.572 (74,81 %) | 3.085 (89,73 %) |

**P4:** los cortes de arriba cuentan filas por año, no una cohorte común. El panel fijo completo usa todos los ID con fila en algún año de 2014–2023 como base. Para cada par consecutivo, la base es la **unión** de ID de esos dos años. «Filas en todos» solo mide existencia del registro; A exige también Site EUI en todos los años requeridos. Los **18.134 pares** observados suman nueve ventanas y un mismo ID puede repetir. Ni esos pares ni el panel fijo son una muestra definitiva.

| Escenario | Período | Base (ID) | Filas en todos | A observadas | Sin información | Cobertura A |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| P4 fijo | 2014–2023 | 3.852 | 208 | 140 | 3.712 | 3,63 % |
| P4 | 2014–2015 | 1.530 | 234 | 234 | 1.296 | 15,29 % |
| P4 | 2015–2016 | 2.777 | 1.461 | 1.447 | 1.330 | 52,11 % |
| P4 | 2016–2017 | 2.885 | 2.629 | 2.587 | 298 | 89,67 % |
| P4 | 2017–2018 | 3.456 | 2.771 | 2.602 | 854 | 75,29 % |
| P4 | 2018–2019 | 3.495 | 3.373 | 2.116 | 1.379 | 60,54 % |
| P4 | 2019–2020 | 3.620 | 3.400 | 2.116 | 1.504 | 58,45 % |
| P4 | 2020–2021 | 3.582 | 3.550 | 2.452 | 1.130 | 68,45 % |
| P4 | 2021–2022 | 3.620 | 3.543 | 2.308 | 1.312 | 63,76 % |
| P4 | 2022–2023 | 3.721 | 3.330 | 2.272 | 1.449 | 61,06 % |
| P10 extremos | 2018 ↔ 2023 | 3.745 | 3.123 | 2.727 | 1.018 | 72,82 % |

### P10 · Reporte, desempeño y cobertura de trayectorias

Según la [ficha oficial de Chicago](https://data.cityofchicago.org/d/xq83-jr8c), cero estrellas significa que no se entregó un reporte o que este no incluyó información obligatoria. Cero se cuenta como observado, pero no como una calificación baja de desempeño. No se reemplazan ausencias por cero, ni calificaciones municipales por ENERGY STAR.

| Ventana | Base: ID en algún año de la ventana | A: todos los valores observados | Falta alguna fila | Todas las filas, algún valor ausente | A con al menos un cero | A con 1–4 en todos los años (% de base) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Extremos 2018 y 2023 | 3.745 | 2.727 (72,82 %) | 622 | 396 | 594 | 2.133 (56,96 %) |
| Seis años, 2018–2023 | 3.803 | 2.521 (66,29 %) | 727 | 555 | 1.123 | 1.398 (36,76 %) |

Los pares con 1–4 en ambos extremos ofrecen cobertura para comparar desempeño, no prueban comparabilidad total. Los seis años observados con 1–4 ofrecen cobertura para estudiar una trayectoria, no prueban mejora sostenida. Definir transiciones, continuidad, tratamiento de exenciones y perfiles por tipo, edad y tamaño queda para revisión.

## Escenarios complementarios

La base son 28.329 filas propiedad-año excepto la última fila, que cuenta los 3.852 ID distintos del período. B de P5 exige tipo distinto de `Not Available`, superficie y ambas EUI positivas. B de los escenarios de dos fuentes de P7 exige consumos no negativos y al menos uno positivo; el cruce por uso exige además tipo conocido e intensidad de GEI no negativa. Son controles diagnósticos, no filtros de elegibilidad. P9 en dos o más años indica disponibilidad, no permanencia como gran emisor.

| P | Escenario | Base | A observadas | Sin información | Cobertura A | Alertas B entre A |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| P2 | Área, tipo, Site EUI y GEI | 28.329 | 21.710 | 6.619 | 76,64 % | 0 |
| P3 | ENERGY STAR + Electricity Use (kBtu) | 28.329 | 19.621 | 8.708 | 69,26 % | 0 |
| P3 | ENERGY STAR + Natural Gas Use (kBtu) | 28.329 | 18.536 | 9.793 | 65,43 % | 1 |
| P3 | ENERGY STAR + Site EUI (kBtu/sq ft) | 28.329 | 19.637 | 8.692 | 69,32 % | 0 |
| P3 | ENERGY STAR + Total GHG Emissions (Metric Tons CO2e) | 28.329 | 18.595 | 9.734 | 65,64 % | 0 |
| P5 | Ambas EUI, tipo y área | 28.329 | 21.581 | 6.748 | 76,18 % | 0 |
| P6 | Área comunitaria + Site EUI (kBtu/sq ft) | 28.329 | 22.692 | 5.637 | 80,10 % | 0 |
| P6 | Área comunitaria + Total GHG Emissions (Metric Tons CO2e) | 28.329 | 21.536 | 6.793 | 76,02 % | 0 |
| P7 | GEI + Electricity Use (kBtu) | 28.329 | 21.694 | 6.635 | 76,58 % | 0 |
| P7 | GEI + Natural Gas Use (kBtu) | 28.329 | 20.292 | 8.037 | 71,63 % | 1 |
| P7 | GEI + District Steam Use (kBtu) | 28.329 | 5.589 | 22.740 | 19,73 % | 8 |
| P7 | GEI + District Chilled Water Use (kBtu) | 28.329 | 5.657 | 22.672 | 19,97 % | 7 |
| P7 | GEI + All Other Fuel Use (kBtu) | 28.329 | 82 | 28.247 | 0,29 % | 0 |
| P7 | Cinco combustibles, sin exigir GEI | 28.329 | 0 | 28.329 | 0,00 % | 0 |
| P7 | Electricidad y gas | 28.329 | 21.484 | 6.845 | 75,84 % | 112 |
| P7 | Electricidad, gas, tipo e intensidad de GEI | 28.329 | 20.272 | 8.057 | 71,56 % | 1 |
| P8 | Año de construcción reportado | 28.329 | 23.297 | 5.032 | 82,24 % | 0 |
| P8 | Año constructivo y de referencia, tipo, área, Site EUI e intensidad de GEI | 28.329 | 21.703 | 6.626 | 76,61 % | 0 |
| P9 | GEI total, tipo y área comunitaria | 28.329 | 21.533 | 6.796 | 76,01 % | 0 |
| P9 | ID con GEI observado en dos o más años | 3.852 | 3.241 | 611 | 84,14 % | 0 |

**Antes de C2B:** aprobar por pregunta unidad, medida, período, campos indispensables, tratamiento de estados, ceros y faltantes, y reglas de elegibilidad. Las preguntas ya están definidas; las muestras todavía no. Registrar el motivo, denominador, solapamientos e impacto en la [bitácora](decisiones_metodologicas.md). No cambiar las preguntas desde este diagnóstico.
