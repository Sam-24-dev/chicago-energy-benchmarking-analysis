# C2B-R2 · Piloto exploratorio de elegibilidad para P4, P7 y P10

**Para revisión del Grupo 3.** Ninguna alternativa C fue aprobada ni aplicada a los datos. El piloto cuantifica cuánto cambia la cobertura cuando se cambia la unidad, el denominador o el tratamiento de un valor. No elimina, imputa ni exporta registros, no calcula M3/M4 ni clasifica trayectorias.

## Preflight y método

- Rama local `feat/c2b-eligibilidad`, base C2A-R8 `0434791468806e1812df38d75b2e14a75e6b56da`. El índice estaba vacío; el único archivo local previo era la [propuesta C2B-R1](matriz_elegibilidad_C2B_propuesta.md), que se conservó por SHA-256.
- Fuente: `data/raw/Chicago_Energy_Benchmarking_20261119.csv`, SHA-256 `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4`. En Python 3.14.0 y pandas 2.3.3, se reutilizaron **solo las celdas 2, 4 y 6** del [Notebook 02](../notebooks/02_limpieza_transformacion.ipynb) (carga, claves/diagnóstico de entrada y tipado). Se ejecutaron en memoria, sin repetir C1 ni el resto de C2A.
- **A** es presencia estructural; **B** son controles técnicos C2A de ese escenario. **C simulada** es una alternativa de elegibilidad, a veces igual a A o B porque reutiliza sus condiciones. No equivale a una regla acordada.
- Los motivos **brutos** pueden solaparse. **Primero** asigna a cada unidad no candidata un único motivo, en el orden de la tabla: permite sumar sin contar dos veces. Se verificó que la unión de motivos equivale al complemento de cada escenario. Los ceros observados nunca se convierten en ausencias.
- Los cortes agrupan por atributos de la propia fila. Para paneles y extremos, tipo y estado se anclan a **2023**; para pares consecutivos, al año final del par. «Sin fila de anclaje» no es lo mismo que una fila con tipo o estado ausente. Este anclaje es solo descriptivo, no supone atributos constantes.

## Auditoría de C2B-R1

Contrasté P1–P10 con las [preguntas definitivas](preguntas_de_negocio.md), la [matriz A/B](matriz_cobertura_preguntas_C2.md), el [plan C2](plan_limpieza_C2.md), el [contrato](contrato_datos.md), el [diccionario](diccionario_datos.md) y el Notebook 02. Las unidades, períodos y recuentos de referencia son consistentes. **No encontré una contradicción que impida el piloto.** Las siguientes precisiones no cambian R1:

| Punto | Hallazgo |
| --- | --- |
| P1–P3 | A/B cuenta campos, no confiabilidad, comparabilidad entre pares ni representatividad del score. Las coberturas de P3 para score con Site EUI o GEI total no incluyen aún los estratos de uso y superficie. |
| P4 | Los 18.134 corresponden a **ID × par de años** con ambas mediciones, no al número de propiedades ni al denominador de todos los pares. Definir faltas de fila y de EUI por separado. La estabilidad de superficie no forma parte de A/B de C2A. |
| P5, P6 y P8 | No extender cifras a requisitos adicionales: P5 requiere fijar la misma población para ambas EUI; P6 usa etiqueta y GEI total en su referencia A/B, no geografía validada ni intensidad GEI; P8 separa año constructivo de desempeño y el año puede referirse a renovación integral. |
| P7 | El escenario operativo de dos fuentes no es la canasta de cinco. Para usar una proporción se necesita un denominador positivo y mantener las ausencias como tales. La intensidad GEI original es por superficie, no la M4 por energía. |
| P9 | GEI total observado no prueba pertenencia recurrente al grupo de grandes emisores. Los denominadores de concentración, composición y permanencia siguen separados. |
| P10 | B de C2A acepta 0–4 como rango del campo, no como escala uniforme de desempeño. Falta fijar cómo usar el indicador de exención, que es independiente de la calificación y de que exista una fila. |

## P4 · Evolución de Site EUI

**Simulaciones C.** Comparé Site EUI observada y positiva (`>0`) con una sensibilidad `>0,5 kBtu/pie²` que examina el umbral de la alerta de C1. No se aplicó la marca R3 ni un filtro por variación de superficie. En ventanas longitudinales se exige cumplir la condición en **todos** los años de la ventana. A y B coincidieron: no hubo Site EUI observada negativa ni igual a cero.

| Escenario (2014–2023) | Base | A/B | C >0 | C >0,5 | No C >0,5 | ID únicos: base → A → C >0,5 |
| --- | --- | --- | --- | --- | --- | --- |
| Cortes anuales · fila propiedad-año | 28.329 | 22.870 / 22.870 | 22.870 (80,73 %) | 22.865 (80,71 %) | 5.464 | 3.852 → 3.467 → 3.466 |
| Panel fijo · propiedad | 3.852 | 140 / 140 | 140 (3,63 %) | 140 (3,63 %) | 3.712 | 3.852 → 140 → 140 |
| Pares consecutivos · ID × par | 28.686 | 18.134 / 18.134 | 18.134 (63,22 %) | 18.129 (63,20 %) | 10.557 | 3.852 → 3.196 → 3.195 |

El panel fijo usa todos los ID con alguna fila en los diez años; **208** tienen fila en los diez. Para cada par, la base es la **unión** de ID en al menos uno de sus años; en total **24.291** pares tienen las dos filas. No sumar pares como propiedades únicas.

### Cobertura temporal

| Corte | Base (filas = ID del año) | A = B = C >0 | C >0,5 | EUI ausente |
| --- | --- | --- | --- | --- |
| 2014 | 243 | 243 | 243 | 0 |
| 2015 | 1.521 | 1.521 | 1.521 | 0 |
| 2016 | 2.717 | 2.688 | 2.687 | 29 |
| 2017 | 2.797 | 2.761 | 2.760 | 36 |
| 2018 | 3.430 | 2.783 | 2.782 | 647 |
| 2019 | 3.438 | 2.243 | 2.242 | 1.195 |
| 2020 | 3.582 | 2.910 | 2.909 | 672 |
| 2021 | 3.550 | 2.576 | 2.576 | 974 |
| 2022 | 3.613 | 2.562 | 2.562 | 1.051 |
| 2023 | 3.438 | 2.583 | 2.583 | 855 |

| Par | Base (ID del par) | Dos filas | A = B = C >0 | C >0,5 |
| --- | --- | --- | --- | --- |
| 2014–2015 | 1.530 | 234 | 234 | 234 |
| 2015–2016 | 2.777 | 1.461 | 1.447 | 1.447 |
| 2016–2017 | 2.885 | 2.629 | 2.587 | 2.586 |
| 2017–2018 | 3.456 | 2.771 | 2.602 | 2.600 |
| 2018–2019 | 3.495 | 3.373 | 2.116 | 2.115 |
| 2019–2020 | 3.620 | 3.400 | 2.116 | 2.115 |
| 2020–2021 | 3.582 | 3.550 | 2.452 | 2.452 |
| 2021–2022 | 3.620 | 3.543 | 2.308 | 2.308 |
| 2022–2023 | 3.721 | 3.330 | 2.272 | 2.272 |

**Motivos de no cumplir C >0,5 en los cortes.** Cortes: 5.464 no candidatos, 0 con dos o más motivos.

| Motivo en orden de atribución | Cortes · bruto / primero |
| --- | --- |
| EUI ausente | 5.459 / 5.459 |
| EUI negativa | 0 / 0 |
| EUI cero | 0 / 0 |
| EUI positiva ≤0,5 | 5 / 5 |

**Motivos de no cumplir C >0,5 en ventanas.** Panel fijo: 3.712 no candidatos, 1.967 con dos o más motivos; Pares: 10.557 no candidatos, 952 con dos o más motivos.

| Motivo en orden de atribución | Panel fijo · bruto / primero | Pares · bruto / primero |
| --- | --- | --- |
| Falta fila | 3.644 / 3.644 | 4.395 / 4.395 |
| Falta EUI en fila existente | 2.035 / 68 | 7.105 / 6.157 |
| EUI negativa | 0 / 0 | 0 / 0 |
| EUI cero | 0 / 0 | 0 / 0 |
| EUI positiva ≤0,5 | 4 / 0 | 9 / 5 |

La cobertura anual cambia mucho por año, y el panel completo retiene pocos ID: no usarlo como único universo. La sensibilidad de 0,5 deja fuera cinco filas y cinco pares adicionales, pero ningún ID del panel fijo. Eso mide el efecto del umbral, no demuestra que esos valores sean errores.

## P7 · Disponibilidad para comparar fuentes

**Simulaciones C.** Distinguir tener los campos de poder usar un denominador: con consumos no negativos, que al menos uno sea positivo basta para que electricidad + gas sea positivo. Si falta un consumo no se evalúa el denominador. No se calcularon proporciones, intensidad de carbono ni energía total.

| Escenario (propiedad-año, 2014–2023) | Base | A/B de referencia | C simulada | No C | ID candidatos |
| --- | --- | --- | --- | --- | --- |
| Campos electricidad y gas observados (C solo presencia) | 28.329 | 21.484 / 21.372 | 21.484 (75,84 %) | 6.845 | 3.419 |
| Ambas fuentes no negativas y al menos una positiva (C técnica) | 28.329 | 21.484 / 21.372 | 21.372 (75,44 %) | 6.957 | 3.416 |
| Además uso conocido e intensidad GEI no negativa observada | 28.329 | 20.272 / 20.271 | 20.271 (71,56 %) | 8.058 | 3.405 |

En la alternativa técnica hay **4** ceros informados de electricidad y **338** de gas que sí cumplen. El motivo «uso desconocido» incluye faltante y `Not Available`. Cobertura por año:

| Año | Base | A dos fuentes | B / C técnica | A con uso e intensidad GEI | B / C conjunta |
| --- | --- | --- | --- | --- | --- |
| 2014 | 243 | 171 | 171 | 168 | 168 |
| 2015 | 1.521 | 1.338 | 1.338 | 1.328 | 1.328 |
| 2016 | 2.717 | 2.468 | 2.468 | 2.454 | 2.454 |
| 2017 | 2.797 | 2.527 | 2.527 | 2.511 | 2.511 |
| 2018 | 3.430 | 2.551 | 2.551 | 2.537 | 2.537 |
| 2019 | 3.438 | 2.060 | 2.060 | 1.085 | 1.085 |
| 2020 | 3.582 | 2.685 | 2.685 | 2.672 | 2.672 |
| 2021 | 3.550 | 2.695 | 2.583 | 2.559 | 2.558 |
| 2022 | 3.613 | 2.568 | 2.568 | 2.549 | 2.549 |
| 2023 | 3.438 | 2.421 | 2.421 | 2.409 | 2.409 |

**Motivos de no cumplir las alternativas técnicas.** Dos fuentes: 6.957 no candidatos, 5.265 con dos o más motivos; Dos fuentes + uso e intensidad: 8.058 no candidatos, 5.695 con dos o más motivos.

| Motivo en orden de atribución | Dos fuentes · bruto / primero | Dos fuentes + uso e intensidad · bruto / primero |
| --- | --- | --- |
| Falta electricidad | 5.316 / 5.316 | 5.316 / 5.316 |
| Falta gas | 6.794 / 1.529 | 6.794 / 1.529 |
| Negativo en electricidad o gas | 1 / 1 | 1 / 1 |
| Dos ceros | 111 / 111 | 111 / 111 |
| Uso desconocido | — | 4.260 / 176 |
| Falta intensidad GEI | — | 6.620 / 925 |
| Intensidad GEI negativa | — | 0 / 0 |

### Otras fuentes, por separado

Mismo denominador de **28.329 filas** por fuente. A y B cuentan presencia y no negatividad respectivamente; la C ilustrativa de “positivo observado” solo sirve como señal de uso, no confunde el cero con un faltante. «Dentro de C técnica» significa dentro de las 21.372 filas de electricidad y gas comparables.

| Fuente (kBtu) | A observada | B no negativa | C >0 | Cero | Negativo | Ausente | Observada dentro de C técnica |
| --- | --- | --- | --- | --- | --- | --- | --- |
| District Steam Use (kBtu) | 5.760 | 5.751 | 590 | 5.161 | 9 | 22.569 | 5.302 |
| District Chilled Water Use (kBtu) | 5.922 | 5.914 | 813 | 5.101 | 8 | 22.407 | 5.611 |
| All Other Fuel Use (kBtu) | 82 | 82 | 82 | 0 | 0 | 28.247 | 60 |

| Año | Base | A vapor distrital | A agua helada distrital | A otros combustibles |
| --- | --- | --- | --- | --- |
| 2014 | 243 | 12 | 31 | 15 |
| 2015 | 1.521 | 60 | 75 | 19 |
| 2016 | 2.717 | 67 | 88 | 17 |
| 2017 | 2.797 | 66 | 94 | 16 |
| 2018 | 3.430 | 82 | 99 | 15 |
| 2019 | 3.438 | 77 | 75 | 0 |
| 2020 | 3.582 | 66 | 96 | 0 |
| 2021 | 3.550 | 2.695 | 2.695 | 0 |
| 2022 | 3.613 | 2.584 | 2.584 | 0 |
| 2023 | 3.438 | 51 | 85 | 0 |

Dentro de C técnica, **5.725** filas tienen al menos otro campo observado y **793** al menos uno positivo; los recuentos por fuente pueden solaparse. En **15.647** no se observó ninguna de esas tres fuentes, lo cual **no** prueba ausencia de uso. La copresencia de las cinco fuentes sigue en **0**. Elegir solo casos con intensidad GEI puede sesgar la composición anual: en **2019** el cruce baja de 2.060 a 1.085 filas; en **2021** se concentran los 112 casos que no pasan el control técnico entre las dos fuentes observadas.

## P10 · Estrellas, años y exención

**Simulaciones C.** En cada ventana, la base es la unión de ID con al menos una fila en los años requeridos: 2018 y 2023 para extremos; los seis años para continuidad. A exige valor en todas las filas requeridas, B verifica rango 0–4. Como alternativa de desempeño, C exige valores observados de **1 a 4** en todos los años requeridos. En este CSV el rango coincide con los códigos observados 1, 1,5, 2, 2,5, 3, 3,5 y 4; se conservan las fracciones. Cero municipal señala falta de reporte o información obligatoria, no bajo desempeño.

| Ventana | ID base | Todas las filas | A/B | A con algún cero | C desempeño | C sin exención `true` | C con `false` conocido en todos los años |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Extremos 2018 y 2023 | 3.745 | 3.123 | 2.727 / 2.727 | 594 | 2.133 (56,96 %) | 2.133 | 0 |
| Continuidad 2018–2023 | 3.803 | 3.076 | 2.521 / 2.521 | 1.123 | 1.398 (36,76 %) | 1.398 | 0 |

La segunda C excluye solo exenciones explícitas presentes en la ventana, **sin** afirmar que el indicador ausente sea `false`. La tercera exige `false` explícito cada año como prueba de sensibilidad. Añadir ese requisito estricto deja **0** casos: en **2023** el indicador falta para las **2.521** calificaciones de desempeño. No se imputa ni se interpreta ese cambio como pérdida real de desempeño. Ninguna alternativa mide mejora sostenida.

### Cobertura temporal y cruce con exención

En la tabla anual, «sin fila» se calcula contra los **3.803 ID** observados en algún año de 2018–2023; las demás columnas cuentan **filas presentes**. Las fracciones son un subconjunto de 1–4. No hubo calificaciones observadas fuera de los códigos indicados.

| Año | Filas | Sin fila de 3.803 ID | Estrella faltante | Cero | 1–4 | Fracción 1–4 | Exención true | Exención false | Exención sin dato |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2018 | 3.430 | 373 | 322 | 419 | 2.689 | 625 | 319 | 3.111 | 0 |
| 2019 | 3.438 | 365 | 215 | 1.094 | 2.129 | 562 | 215 | 3.223 | 0 |
| 2020 | 3.582 | 221 | 174 | 545 | 2.863 | 644 | 174 | 3.408 | 0 |
| 2021 | 3.550 | 253 | 296 | 724 | 2.530 | 649 | 296 | 3.254 | 0 |
| 2022 | 3.613 | 190 | 285 | 813 | 2.515 | 651 | 285 | 3.328 | 0 |
| 2023 | 3.438 | 365 | 353 | 564 | 2.521 | 711 | 353 | 0 | 3.085 |

| Calificación (filas 2018–2023) | Exención true | Exención false | Exención sin dato |
| --- | --- | --- | --- |
| Calificación ausente | 1.642 | 3 | 0 |
| Cero | 0 | 3.595 | 564 |
| Desempeño 1–4 | 0 | 12.726 | 2.521 |

**Motivos de no cumplir C desempeño.** Extremos: 1.612 no candidatos, 297 con dos o más motivos; Seis años: 2.405 no candidatos, 833 con dos o más motivos.

| Motivo en orden de atribución | Extremos · bruto / primero | Seis años · bruto / primero |
| --- | --- | --- |
| Falta fila | 622 / 622 | 727 / 727 |
| Calificación ausente en fila existente | 519 / 396 | 757 / 555 |
| Cero observado | 768 / 594 | 1.823 / 1.123 |
| Calificación fuera de códigos observados | 0 / 0 | 0 / 0 |

### Sensibilidad a documentación de exención

| Ventana | C desempeño con algún true | C desempeño con indicador faltante | No C sin true / ≥2 motivos | No C con false en todos / ≥2 motivos |
| --- | --- | --- | --- | --- |
| Extremos | 0 | 2.133 | 1.612 / 635 | 3.745 / 1.398 |
| Seis años | 0 | 1.398 | 2.405 / 1.020 | 3.803 / 2.257 |

El criterio «sin true» no añade rechazos exclusivos; `false` obligatorio añade **2.133** rechazos exclusivos en extremos y **1.398** en seis años, todos por documentación ausente. Para reproducir el solapamiento, agregar al orden anterior «algún `true`», y luego «indicador ausente en una fila existente» para el escenario estricto. Hay **516 / 754** ID con `true` y **3.085 / 3.085** con indicador ausente, respectivamente, sobre la base de cada ventana (recuentos brutos). La continuidad puede favorecer a reportantes persistentes; mantener separado este sesgo del efecto de la documentación de 2023.

## Cobertura por tipo y estado

Tipo: cinco categorías con mayor frecuencia en el universo original; las demás se agrupan, y se preserva «Sin tipo». Son agrupaciones para mostrar cobertura, no estratos analíticos ni exclusiones. Para cada grupo se muestra candidato/denominador; ver las tablas principales para A/B y las ventanas exactas. Los denominadores pueden contener un mismo ID varias veces si la unidad es fila o par.

| Tipo | P4 cortes >0,5 | P4 panel >0,5 | P4 pares >0,5 | P7 C técnica | P7 C conjunta | P10 extremos 1–4 | P10 seis años 1–4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| College/University | 776/796 | 8/87 | 613/778 | 682/796 | 675/796 | 63/87 | 19/87 |
| Hotel | 658/682 | 0/81 | 517/682 | 647/682 | 603/682 | 62/81 | 41/81 |
| K-12 School | 3.107/3.503 | 1/528 | 2.128/3.478 | 3.032/3.503 | 3.018/3.503 | 306/528 | 18/528 |
| Multifamily Housing | 11.133/11.278 | 0/1.355 | 8.976/11.278 | 10.863/11.278 | 10.254/11.278 | 1.109/1.355 | 884/1.355 |
| Office | 3.122/3.214 | 108/365 | 2.592/3.061 | 2.445/3.214 | 2.342/3.214 | 281/365 | 226/365 |
| Otros usos observados | 3.891/4.602 | 23/944 | 3.133/4.555 | 3.527/4.602 | 3.379/4.602 | 312/944 | 210/944 |
| Sin tipo | 178/4.254 | 0/78 | 170/4.254 | 176/4.254 | 0/4.254 | 0/78 | 0/78 |
| Sin fila de anclaje | — | 0/414 | 0/600 | — | — | 0/307 | 0/365 |

| Estado registrado | P4 cortes >0,5 | P4 panel >0,5 | P4 pares >0,5 | P7 C técnica | P7 C conjunta | P10 extremos 1–4 | P10 seis años 1–4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Exempt | 3/957 | — | 1/957 | 3/957 | 3/957 | — | — |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 |
| Not Submitted | 49/3.867 | 0/542 | 21/3.867 | 35/3.867 | 35/3.867 | 0/542 | 0/542 |
| Submitted | 17.346/17.572 | 140/2.584 | 13.686/17.329 | 16.085/17.572 | 15.016/17.572 | 2.133/2.584 | 1.398/2.584 |
| Submitted Data | 5.467/5.621 | — | 4.421/5.621 | 5.249/5.621 | 5.217/5.621 | — | — |
| Sin fila de anclaje | — | 0/414 | 0/600 | — | — | 0/307 | 0/365 |

El agrupamiento conserva las etiquetas reportadas (no fusiona `Submitted` con `Submitted Data`). «—» significa que no hay unidades de ese grupo en el escenario, no un porcentaje de cero.

## Receta de reproducción

1. Desde la raíz, cargar en una sesión temporal las celdas 2, 4 y 6 del Notebook 02, en ese orden, para obtener `datos` y `original`. No ejecutar el notebook completo ni guardar salidas. Registrar la versión de Python/pandas y el hash de entrada.
2. Para una ventana, pivotar por `ID` y `Data Year` con una marca de fila existente y, por separado, con el campo de interés. La base de la ventana es `fila.any(axis=1)`; todas las condiciones de desempeño se reducen con `all(axis=1)` **después** de convertir comparaciones ausentes en falso. Condicionar motivos de «valor ausente» a fila existente.
3. Usar los siguientes predicados sobre la copia tipada, sin asignar resultados al conjunto original:

| Escenario | Predicados en memoria |
| --- | --- |
| P4 | A: `EUI.notna()`; B: `EUI >= 0`; alternativas C: `EUI > 0`, `EUI > 0.5`. Cortes: por fila. Panel: todos los diez años por ID. Pares: ambos años del par, repetido para las nueve ventanas. |
| P7 | A2: ambos consumos informados. B2: `(elec >= 0) & (gas >= 0) & ((elec > 0) o (gas > 0))`. A conjunta: A2 con uso e intensidad GEI informados; B conjunta: B2 con uso distinto de `Not Available` y de ausente e intensidad GEI `>= 0`. Para cada otra fuente contar presencia, no negatividad y positividad por separado. |
| P10 | A: todas las estrellas observadas; B: todos los valores en 0–4. C desempeño: todos pertenecen a `{1, 1.5, 2, 2.5, 3, 3.5, 4}`. Alternativas: además ningún indicador `true`, o todos explícitamente `false`. No usar un indicador faltante como `false`. |

4. Contar por unidad y grupo. Para cada motivo usar una máscara booleana; contar el bruto, el número de unidades con suma de motivos ≥2 y el primer motivo en el orden publicado. Verificar que `candidatos + sin candidato = base`, la suma de motivos exclusivos coincide con el complemento y los subtotales por grupo regresan al total.
5. **Integridad verificada:** 28.329 × 30, 197.703 ausencias en las mismas posiciones, 20 conversiones ya implementadas en C2A, mismas claves `ID`, `Row_ID`, `Data Year` y cero duplicados de clave. La huella de la copia tipada antes y después del piloto fue idéntica. El CSV, C1, Notebook 02, la matriz R1 y la bitácora conservaron sus hashes. **Cero filas eliminadas o imputadas y ninguna exportación.**

## Decisiones recomendadas para el Grupo 3

| Prioridad | Recomendación para decidir en C2B-R3 | Aún pendiente |
| --- | --- | --- |
| P4 | Mantener cortes y pares como vistas complementarias; usar el panel fijo solo con su cobertura explícita. Tratar `>0,5` como sensibilidad, no como corte probado. | Definir validez analítica y continuidad. El umbral de superficie de PR #4 queda fuera de este piloto. |
| P7 | Usar dos fuentes observadas y denominador positivo como punto de partida **a revisar**, con intensidad GEI de origen y otros combustibles como análisis separados. | Elegir canasta, controles de signo y comparabilidad por uso. No sumar fuentes parciales como energía total ni recalcular M3/M4. |
| P10 | Separar reporte, calificación, exención y trayectoria. No hacer obligatorio `false` en cada año sin resolver la cobertura de 2023. | Verificar la procedencia de los faltantes de exención y acordar cómo reportar elegibilidad desconocida y continuidad. No calificar mejora sostenida todavía. |

**Siguiente paso:** acordar y registrar las tres decisiones con sus denominadores; después, con autorización separada, convertir solo las reglas aprobadas en indicadores trazables en memoria y comparar sensibilidad por año, uso y estado. Mantener la base íntegra y dejar fuera C3 y las métricas de Luis.
