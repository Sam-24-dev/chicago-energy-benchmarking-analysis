# C2B-R2B · Piloto de elegibilidad de las siete preguntas restantes

**Para revisión del Grupo 3.** P1, P2, P3, P5, P6, P8 y P9 completan el diagnóstico iniciado para P4, P7 y P10 en [R2 con la corrección R2A](piloto_elegibilidad_C2B_R2.md). **Ningún escenario C está aprobado.** No se elimina, imputa ni exporta ninguna fila; tampoco se adelanta C3 o se implementan métricas del PR #4.

## Preflight, fuentes y método

- Rama local `feat/c2b-eligibilidad`; `HEAD` y `origin/main` en `0434791468806e1812df38d75b2e14a75e6b56da`. Antes del piloto, solo estaban los dos documentos locales de [R1](matriz_elegibilidad_C2B_propuesta.md) y R2/R2A, sin rastrear. Índice vacío; ambos conservan sus hashes.
- Fuente: `data/raw/Chicago_Energy_Benchmarking_20261119.csv`, SHA-256 `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4`. En Python 3.14.0 y pandas 2.3.3 se reutilizaron en memoria **solo las celdas 2, 4 y 6** del [Notebook 02](../notebooks/02_limpieza_transformacion.ipynb) para cargar, verificar claves y tipar la base. No se repitió la exploración ni el resto de C2A.
- Fuentes metodológicas: [preguntas definitivas](preguntas_de_negocio.md), [cobertura C2A](matriz_cobertura_preguntas_C2.md), [plan de limpieza](plan_limpieza_C2.md), [contrato del CSV](contrato_datos.md) y [diccionario](diccionario_datos.md).
- **A** cuenta campos requeridos observados. **B** aplica los controles técnicos indicados; no demuestra comparabilidad ni confiabilidad. **C** es una simulación de elegibilidad. En las tablas, **C2A** significa que se reprodujo exactamente un recuento A/B publicado; **R2B** identifica combinaciones o variantes medidas en este piloto. La base es **28.329** filas por escenario salvo los universos longitudinales de P9.
- Unidades y campos: cada fila es una propiedad o campus por `Data Year`. Uso = `Primary Property Type`; conocido = observado y distinto de `Not Available`. Superficie = `Gross Floor Area - Buildings (sq ft)`; Site EUI y Weather Normalized Site EUI en kBtu/pie²; GEI total = `Total GHG Emissions (Metric Tons CO2e)`; intensidad GEI = `GHG Intensity (kg CO2e/sq ft)`; estado = `Reporting Status`. Etiqueta = `Community Area`. En variantes «con uso y superficie», A comprueba presencia y B agrega superficie positiva; C exige tipo conocido. En P5 el B contextual también exige tipo conocido, y el B de la réplica C2A exige además que ambas EUI sean positivas.
- Se separan faltante, signo o rango inválido y criterio de sensibilidad; un cero informado no es ausente. Los motivos se evalúan como máscaras booleanas. **Bruto** puede contarse en varias razones; **exclusivo** se atribuye al primer motivo en el orden publicado. Se validó, en todos los escenarios, que candidatos + motivos exclusivos = base y la unión de motivos = complemento de C. «≥2 motivos» cuenta unidades, no pares de motivos. R1–R3 no se usaron como filtros.
- Desgloses: cada celda muestra candidato/base, no porcentaje. El año es `Data Year`, el estado es literal. Tipo muestra los cinco usos más frecuentes del universo, «Otros usos observados» y «Sin tipo». P6 muestra las ocho etiquetas literales más frecuentes, otras etiquetas y sin etiqueta; no canoniza ninguna. Para **ID** longitudinal de P9, el uso/estado se describe por la fila de 2023, o «Sin fila 2023», sin asumir que fue constante. Un **—** indica que el grupo no existe para esa unidad. Los cortes de superficie exploratorios son 50.000, 100.000, 200.000 y 500.000 pies², con extremos derechos incluidos en los primeros cuatro tramos; no se aprobaron intervalos ni tamaños mínimos.

## P1 · Consumo atípico entre pares

Unidad propiedad-año, 2014–2023; `ID` y año completos y únicos en combinación. El rango de superficie se usa solo para contar pares comparables. No se recortaron extremos válidos, no hay rankings, ni se calculó M2. El umbral de 0,5 deja cinco filas menos; se debe justificar el indicador y su validez antes de definir una muestra. Comparar en estratos puede dejar poco representados los tipos con pocos reportes.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P1.1 | Positiva | Tipo observado y conocido, área positiva, Site EUI observada y positiva. A requiere observar los tres campos; B no exige uso conocido y acepta EUI no negativa. |
| P1.2 | Mayor que 0,5 | Mismos requisitos que P1.1, con Site EUI >0,5 kBtu/pie² como sensibilidad, no como definición de atípico. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1.1 | 28.329 | 22.692 | 22.692 | C2A | 22.692 | 5.637 | 80,10 % | 5.036 |
| P1.2 | 28.329 | 22.692 | 22.692 | C2A | 22.687 | 5.642 | 80,08 % | 5.036 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P1.1 | Falta uso | 4.254 | 4.254 |
| P1.1 | Falta superficie | 2.225 | 776 |
| P1.1 | Falta Site EUI | 5.459 | 607 |
| P1.1 | uso Not Available | 6 | 0 |
| P1.2 | Falta uso | 4.254 | 4.254 |
| P1.2 | Falta superficie | 2.225 | 776 |
| P1.2 | Falta Site EUI | 5.459 | 607 |
| P1.2 | uso Not Available | 6 | 0 |
| P1.2 | Site EUI >0 y ≤0,5 | 5 | 5 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P1.1 | P1.2 |
| --- | --- | --- |
| 2014 | 243/243 | 243/243 |
| 2015 | 1.521/1.521 | 1.521/1.521 |
| 2016 | 2.688/2.717 | 2.687/2.717 |
| 2017 | 2.761/2.797 | 2.760/2.797 |
| 2018 | 2.783/3.430 | 2.782/3.430 |
| 2019 | 2.065/3.438 | 2.064/3.438 |
| 2020 | 2.910/3.582 | 2.909/3.582 |
| 2021 | 2.576/3.550 | 2.576/3.550 |
| 2022 | 2.562/3.613 | 2.562/3.613 |
| 2023 | 2.583/3.438 | 2.583/3.438 |

| Tipo | P1.1 | P1.2 |
| --- | --- | --- |
| College/University | 778/796 | 776/796 |
| Hotel | 658/682 | 658/682 |
| K-12 School | 3.108/3.503 | 3.107/3.503 |
| Multifamily Housing | 11.134/11.278 | 11.133/11.278 |
| Office | 3.122/3.214 | 3.122/3.214 |
| Otros usos observados | 3.892/4.602 | 3.891/4.602 |
| Sin tipo | 0/4.254 | 0/4.254 |

| Estado | P1.1 | P1.2 |
| --- | --- | --- |
| Exempt | 3/957 | 3/957 |
| Not Covered 2024 | 0/312 | 0/312 |
| Not Submitted | 50/3.867 | 49/3.867 |
| Submitted | 17.171/17.572 | 17.168/17.572 |
| Submitted Data | 5.468/5.621 | 5.467/5.621 |

| Rango de superficie (pies²) | P1.1 | P1.2 |
| --- | --- | --- |
| (0; 50.000] | 174/339 | 174/339 |
| (100.000; 200.000] | 6.108/6.961 | 6.108/6.961 |
| (200.000; 500.000] | 5.241/5.717 | 5.241/5.717 |
| (50.000; 100.000] | 8.345/10.120 | 8.340/10.120 |
| >500.000 | 2.824/2.967 | 2.824/2.967 |
| Sin superficie | 0/2.225 | 0/2.225 |

</details>

## P2 · Completitud de reportes

Unidad propiedad-año, 2014–2023. La completitud conserva las **28.329 filas**, aun cuando un escenario para energía no pueda usarlas. El perfil contó faltantes independientemente por campo × año, campo × uso original (más sin tipo, **63** grupos) y campo × estado. Las tablas de uso agrupan los usos menos frecuentes para lectura, no para elegibilidad. En las **7.278 filas de 2014–2017** son estructurales los vacíos de agua, estrellas e indicador de exención: esos campos se añadieron en 2018 según el diccionario auditado. No se atribuyen a ese cambio los demás faltantes ni el caso de exención de 2023 (véase R2A). Cero observado no es faltante. La disponibilidad no demuestra confiabilidad y no se calculó un puntaje de calidad.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P2.1 | Universo de completitud | Todas las filas para el diagnóstico. A/B de referencia comprueban estado observado; no se excluye una fila por incompleta. |
| P2.2 | Campos para energía | Uso conocido, superficie positiva y Site EUI observada no negativa. A observa los tres campos; B agrega positividad de área y no negatividad de EUI. |
| P2.3 | Campos para energía y GEI total | Añadir GEI total observado y no negativo a P2.2. A requiere esos cuatro campos; B controla magnitudes. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P2.1 | 28.329 | 28.329 | 28.329 | C2A | 28.329 | 0 | 100,00 % | 0 |
| P2.2 | 28.329 | 22.692 | 22.692 | R2B | 22.692 | 5.637 | 80,10 % | 5.036 |
| P2.3 | 28.329 | 21.710 | 21.710 | C2A | 21.710 | 6.619 | 76,64 % | 5.636 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P2.1 | Ningún motivo observado | 0 | 0 |
| P2.2 | Falta uso | 4.254 | 4.254 |
| P2.2 | Falta superficie | 2.225 | 776 |
| P2.2 | Falta Site EUI | 5.459 | 607 |
| P2.2 | uso Not Available | 6 | 0 |
| P2.3 | Falta uso | 4.254 | 4.254 |
| P2.3 | Falta superficie | 2.225 | 776 |
| P2.3 | Falta Site EUI | 5.459 | 607 |
| P2.3 | Falta GEI total | 6.615 | 982 |
| P2.3 | uso Not Available | 6 | 0 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P2.1 | P2.2 | P2.3 |
| --- | --- | --- | --- |
| 2014 | 243/243 | 243/243 | 240/243 |
| 2015 | 1.521/1.521 | 1.521/1.521 | 1.511/1.521 |
| 2016 | 2.717/2.717 | 2.688/2.717 | 2.673/2.717 |
| 2017 | 2.797/2.797 | 2.761/2.797 | 2.745/2.797 |
| 2018 | 3.430/3.430 | 2.783/3.430 | 2.769/3.430 |
| 2019 | 3.438/3.438 | 2.065/3.438 | 1.196/3.438 |
| 2020 | 3.582/3.582 | 2.910/3.582 | 2.896/3.582 |
| 2021 | 3.550/3.550 | 2.576/3.550 | 2.559/3.550 |
| 2022 | 3.613/3.613 | 2.562/3.613 | 2.549/3.613 |
| 2023 | 3.438/3.438 | 2.583/3.438 | 2.572/3.438 |

| Tipo | P2.1 | P2.2 | P2.3 |
| --- | --- | --- | --- |
| College/University | 796/796 | 778/796 | 770/796 |
| Hotel | 682/682 | 658/682 | 615/682 |
| K-12 School | 3.503/3.503 | 3.108/3.503 | 3.096/3.503 |
| Multifamily Housing | 11.278/11.278 | 11.134/11.278 | 10.514/11.278 |
| Office | 3.214/3.214 | 3.122/3.214 | 2.974/3.214 |
| Otros usos observados | 4.602/4.602 | 3.892/4.602 | 3.741/4.602 |
| Sin tipo | 4.254/4.254 | 0/4.254 | 0/4.254 |

| Estado | P2.1 | P2.2 | P2.3 |
| --- | --- | --- | --- |
| Exempt | 957/957 | 3/957 | 3/957 |
| Not Covered 2024 | 312/312 | 0/312 | 0/312 |
| Not Submitted | 3.867/3.867 | 50/3.867 | 50/3.867 |
| Submitted | 17.572/17.572 | 17.171/17.572 | 16.216/17.572 |
| Submitted Data | 5.621/5.621 | 5.468/5.621 | 5.441/5.621 |

</details>

## P3 · ENERGY STAR, Site EUI y GEI total

Unidad propiedad-año, 2014–2023. Se comparan los pares por separado y las tres variables juntas. Ausencia de score y score fuera de 1–100 son motivos distintos; se separan también faltantes y signos inválidos en las medidas. Agregar uso y superficie reduce el cruce con Site EUI, pero no el cruce con GEI total ni el triple en este CSV: no extrapolarlo a otro universo. La cobertura puede seleccionar propiedades con score disponible. No se calcularon correlaciones ni cuadrantes.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P3.1 | Site EUI | Score observado en 1–100 y Site EUI observada no negativa. A cuenta presencia; B controla rango y signo. |
| P3.2 | Site EUI + uso y superficie | Añadir uso conocido y área positiva a P3.1. |
| P3.3 | GEI total | Score observado en 1–100 y GEI total observado no negativo. A cuenta presencia; B controla rango y signo. |
| P3.4 | GEI total + uso y superficie | Añadir uso conocido y área positiva a P3.3. |
| P3.5 | Ambas medidas | Score en 1–100 y ambas medidas observadas no negativas. |
| P3.6 | Ambas medidas + uso y superficie | Añadir uso conocido y área positiva a P3.5. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P3.1 | 28.329 | 19.637 | 19.637 | C2A | 19.637 | 8.692 | 69,32 % | 5.459 |
| P3.2 | 28.329 | 19.500 | 19.500 | R2B | 19.500 | 8.829 | 68,83 % | 5.637 |
| P3.3 | 28.329 | 18.595 | 18.595 | C2A | 18.595 | 9.734 | 65,64 % | 5.573 |
| P3.4 | 28.329 | 18.595 | 18.595 | R2B | 18.595 | 9.734 | 65,64 % | 5.713 |
| P3.5 | 28.329 | 18.595 | 18.595 | C2A | 18.595 | 9.734 | 65,64 % | 5.577 |
| P3.6 | 28.329 | 18.595 | 18.595 | R2B | 18.595 | 9.734 | 65,64 % | 5.714 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P3.1 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.1 | Falta Site EUI | 5.459 | 0 |
| P3.2 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.2 | Falta Site EUI | 5.459 | 0 |
| P3.2 | Falta uso | 4.254 | 137 |
| P3.2 | Falta superficie | 2.225 | 0 |
| P3.2 | uso Not Available | 6 | 0 |
| P3.3 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.3 | Falta GEI total | 6.615 | 1.042 |
| P3.4 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.4 | Falta GEI total | 6.615 | 1.042 |
| P3.4 | Falta uso | 4.254 | 0 |
| P3.4 | Falta superficie | 2.225 | 0 |
| P3.4 | uso Not Available | 6 | 0 |
| P3.5 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.5 | Falta Site EUI | 5.459 | 0 |
| P3.5 | Falta GEI total | 6.615 | 1.042 |
| P3.6 | Falta ENERGY STAR Score | 8.692 | 8.692 |
| P3.6 | Falta Site EUI | 5.459 | 0 |
| P3.6 | Falta GEI total | 6.615 | 1.042 |
| P3.6 | Falta uso | 4.254 | 0 |
| P3.6 | Falta superficie | 2.225 | 0 |
| P3.6 | uso Not Available | 6 | 0 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P3.1 | P3.2 | P3.3 | P3.4 | P3.5 | P3.6 |
| --- | --- | --- | --- | --- | --- | --- |
| 2014 | 200/243 | 200/243 | 197/243 | 197/243 | 197/243 | 197/243 |
| 2015 | 1.200/1.521 | 1.200/1.521 | 1.191/1.521 | 1.191/1.521 | 1.191/1.521 | 1.191/1.521 |
| 2016 | 2.300/2.717 | 2.300/2.717 | 2.286/2.717 | 2.286/2.717 | 2.286/2.717 | 2.286/2.717 |
| 2017 | 2.389/2.797 | 2.389/2.797 | 2.374/2.797 | 2.374/2.797 | 2.374/2.797 | 2.374/2.797 |
| 2018 | 2.385/3.430 | 2.385/3.430 | 2.372/3.430 | 2.372/3.430 | 2.372/3.430 | 2.372/3.430 |
| 2019 | 1.893/3.438 | 1.756/3.438 | 953/3.438 | 953/3.438 | 953/3.438 | 953/3.438 |
| 2020 | 2.527/3.582 | 2.527/3.582 | 2.515/3.582 | 2.515/3.582 | 2.515/3.582 | 2.515/3.582 |
| 2021 | 2.241/3.550 | 2.241/3.550 | 2.227/3.550 | 2.227/3.550 | 2.227/3.550 | 2.227/3.550 |
| 2022 | 2.251/3.613 | 2.251/3.613 | 2.239/3.613 | 2.239/3.613 | 2.239/3.613 | 2.239/3.613 |
| 2023 | 2.251/3.438 | 2.251/3.438 | 2.241/3.438 | 2.241/3.438 | 2.241/3.438 | 2.241/3.438 |

| Tipo | P3.1 | P3.2 | P3.3 | P3.4 | P3.5 | P3.6 |
| --- | --- | --- | --- | --- | --- | --- |
| College/University | 0/796 | 0/796 | 0/796 | 0/796 | 0/796 | 0/796 |
| Hotel | 627/682 | 627/682 | 586/682 | 586/682 | 586/682 | 586/682 |
| K-12 School | 3.100/3.503 | 3.100/3.503 | 3.088/3.503 | 3.088/3.503 | 3.088/3.503 | 3.088/3.503 |
| Multifamily Housing | 10.823/11.278 | 10.823/11.278 | 10.212/11.278 | 10.212/11.278 | 10.212/11.278 | 10.212/11.278 |
| Office | 2.892/3.214 | 2.892/3.214 | 2.748/3.214 | 2.748/3.214 | 2.748/3.214 | 2.748/3.214 |
| Otros usos observados | 2.058/4.602 | 2.058/4.602 | 1.961/4.602 | 1.961/4.602 | 1.961/4.602 | 1.961/4.602 |
| Sin tipo | 137/4.254 | 0/4.254 | 0/4.254 | 0/4.254 | 0/4.254 | 0/4.254 |

| Estado | P3.1 | P3.2 | P3.3 | P3.4 | P3.5 | P3.6 |
| --- | --- | --- | --- | --- | --- | --- |
| Exempt | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 |
| Not Submitted | 25/3.867 | 25/3.867 | 25/3.867 | 25/3.867 | 25/3.867 | 25/3.867 |
| Submitted | 14.835/17.572 | 14.698/17.572 | 13.817/17.572 | 13.817/17.572 | 13.817/17.572 | 13.817/17.572 |
| Submitted Data | 4.775/5.621 | 4.775/5.621 | 4.751/5.621 | 4.751/5.621 | 4.751/5.621 | 4.751/5.621 |

</details>

## P5 · Normalización por clima

Unidad propiedad-año, 2014–2023. Una sola máscara por fila se aplica a ambas EUI; no se mezclan unidades ni años y los estratos dependen del mismo uso y tamaño. Las diferentes exigencias de positividad con contexto dan la misma cobertura en esta copia, no son reglas equivalentes en general. Una comparación futura de cambios relativos necesita un denominador válido y reportar la posible selección de propiedades con EUI normalizada. No se calcularon cambios relativos, percentiles ni rankings.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P5.1 | Par observado y no negativo | Site EUI bruta y normalizada observadas en la misma fila, ambas no negativas. |
| P5.2 | Par + contexto, descriptiva | Añadir uso conocido y superficie positiva a P5.1. |
| P5.3 | Par + contexto, EUI bruta positiva | Además, Site EUI bruta >0; es la condición del denominador si luego se expresa un cambio relativo. No se calcula la razón. |
| P5.4 | Par + contexto, ambas positivas | Ambas EUI >0 y mismo contexto. Reproduce A/B de C2A para el escenario con tipo y área. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P5.1 | 28.329 | 21.759 | 21.759 | C2A | 21.759 | 6.570 | 76,81 % | 5.458 |
| P5.2 | 28.329 | 21.581 | 21.581 | R2B | 21.581 | 6.748 | 76,18 % | 5.636 |
| P5.3 | 28.329 | 21.581 | 21.581 | R2B | 21.581 | 6.748 | 76,18 % | 5.636 |
| P5.4 | 28.329 | 21.581 | 21.581 | C2A | 21.581 | 6.748 | 76,18 % | 5.636 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P5.1 | Falta Site EUI | 5.459 | 5.459 |
| P5.1 | Falta EUI normalizada | 6.569 | 1.111 |
| P5.2 | Falta Site EUI | 5.459 | 5.459 |
| P5.2 | Falta EUI normalizada | 6.569 | 1.111 |
| P5.2 | Falta uso | 4.254 | 178 |
| P5.2 | Falta superficie | 2.225 | 0 |
| P5.2 | uso Not Available | 6 | 0 |
| P5.3 | Falta Site EUI | 5.459 | 5.459 |
| P5.3 | Falta EUI normalizada | 6.569 | 1.111 |
| P5.3 | Falta uso | 4.254 | 178 |
| P5.3 | Falta superficie | 2.225 | 0 |
| P5.3 | uso Not Available | 6 | 0 |
| P5.4 | Falta Site EUI | 5.459 | 5.459 |
| P5.4 | Falta EUI normalizada | 6.569 | 1.111 |
| P5.4 | Falta uso | 4.254 | 178 |
| P5.4 | Falta superficie | 2.225 | 0 |
| P5.4 | uso Not Available | 6 | 0 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P5.1 | P5.2 | P5.3 | P5.4 |
| --- | --- | --- | --- | --- |
| 2014 | 230/243 | 230/243 | 230/243 | 230/243 |
| 2015 | 1.504/1.521 | 1.504/1.521 | 1.504/1.521 | 1.504/1.521 |
| 2016 | 2.658/2.717 | 2.658/2.717 | 2.658/2.717 | 2.658/2.717 |
| 2017 | 2.716/2.797 | 2.716/2.797 | 2.716/2.797 | 2.716/2.797 |
| 2018 | 2.727/3.430 | 2.727/3.430 | 2.727/3.430 | 2.727/3.430 |
| 2019 | 1.360/3.438 | 1.182/3.438 | 1.182/3.438 | 1.182/3.438 |
| 2020 | 2.880/3.582 | 2.880/3.582 | 2.880/3.582 | 2.880/3.582 |
| 2021 | 2.553/3.550 | 2.553/3.550 | 2.553/3.550 | 2.553/3.550 |
| 2022 | 2.549/3.613 | 2.549/3.613 | 2.549/3.613 | 2.549/3.613 |
| 2023 | 2.582/3.438 | 2.582/3.438 | 2.582/3.438 | 2.582/3.438 |

| Tipo | P5.1 | P5.2 | P5.3 | P5.4 |
| --- | --- | --- | --- | --- |
| College/University | 734/796 | 734/796 | 734/796 | 734/796 |
| Hotel | 626/682 | 626/682 | 626/682 | 626/682 |
| K-12 School | 3.086/3.503 | 3.086/3.503 | 3.086/3.503 | 3.086/3.503 |
| Multifamily Housing | 10.517/11.278 | 10.517/11.278 | 10.517/11.278 | 10.517/11.278 |
| Office | 2.933/3.214 | 2.933/3.214 | 2.933/3.214 | 2.933/3.214 |
| Otros usos observados | 3.685/4.602 | 3.685/4.602 | 3.685/4.602 | 3.685/4.602 |
| Sin tipo | 178/4.254 | 0/4.254 | 0/4.254 | 0/4.254 |

| Estado | P5.1 | P5.2 | P5.3 | P5.4 |
| --- | --- | --- | --- | --- |
| Exempt | 3/957 | 3/957 | 3/957 | 3/957 |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 0/312 |
| Not Submitted | 28/3.867 | 28/3.867 | 28/3.867 | 28/3.867 |
| Submitted | 16.303/17.572 | 16.125/17.572 | 16.125/17.572 | 16.125/17.572 |
| Submitted Data | 5.425/5.621 | 5.425/5.621 | 5.425/5.621 | 5.425/5.621 |

| Rango de superficie (pies²) | P5.1 | P5.2 | P5.3 | P5.4 |
| --- | --- | --- | --- | --- |
| (0; 50.000] | — | 154/339 | 154/339 | 154/339 |
| (100.000; 200.000] | — | 5.856/6.961 | 5.856/6.961 | 5.856/6.961 |
| (200.000; 500.000] | — | 4.980/5.717 | 4.980/5.717 | 4.980/5.717 |
| (50.000; 100.000] | — | 7.947/10.120 | 7.947/10.120 | 7.947/10.120 |
| >500.000 | — | 2.644/2.967 | 2.644/2.967 | 2.644/2.967 |
| Sin superficie | — | 0/2.225 | 0/2.225 | 0/2.225 |

</details>

## P6 · Cobertura comunitaria

Unidad propiedad-año, 2014–2023. Se compararon medidas separadas por etiqueta literal, año, uso, superficie y estado. Diferenciar GEI total (toneladas métricas) de intensidad GEI (kg CO₂e/pie²); ninguna es la M4. Hay **308** filas sin etiqueta, **15** sin par de coordenadas (faltan ambas, no una sola), **9** con etiqueta y sin par, y **302** sin etiqueta pero con par. Se observaron **157** etiquetas literales y **80** al convertir letras a mayúsculas en una comparación en memoria, no una recodificación; quitar espacios externos no reduce más ese número. No equivale a validar un catálogo oficial ni a identificar áreas correctas. Ejemplos:

| Etiqueta conservada | Forma en mayúsculas para detectar variantes | Filas |
| --- | --- | --- |
| LAKE VIEW | LAKE VIEW | 1.274 |
| Lake View | LAKE VIEW | 301 |
| Lakeview | LAKEVIEW | 3 |
| OHARE | OHARE | 242 |
| Ohare | OHARE | 30 |
| O'Hare | O'HARE | 7 |
| outside Chicago, in Bedford Park | OUTSIDE CHICAGO, IN BEDFORD PARK | 1 |

Se contaron las etiquetas exactas antes de agrupar para mostrar cobertura. La presencia de coordenadas no garantiza localización correcta; no se asignó ubicación automáticamente ni se generó mapa. Pedir coordenadas para un agregado sin mapa quitaría casos sin aportar una verificación geográfica.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P6.1 | Etiqueta + Site EUI + GEI total | Etiqueta observada y ambas medidas, Site EUI y GEI total, observadas no negativas. No exige geocodificación. |
| P6.2 | Site EUI + etiqueta | Etiqueta y Site EUI observadas, EUI no negativa. |
| P6.3 | Site EUI + etiqueta, uso y superficie | Añadir uso conocido y área positiva a P6.2. |
| P6.4 | Site EUI + contexto + coordenadas | Añadir par latitud/longitud observado a P6.3; esto no valida ubicación. |
| P6.5 | GEI total + etiqueta | Etiqueta y GEI total observados, GEI no negativo. |
| P6.6 | GEI total + etiqueta, uso y superficie | Añadir uso conocido y área positiva a P6.5. |
| P6.7 | GEI total + contexto + coordenadas | Añadir par de coordenadas observado a P6.6. |
| P6.8 | Intensidad GEI + etiqueta | Etiqueta e intensidad GEI de origen observadas, intensidad no negativa. |
| P6.9 | Intensidad GEI + etiqueta, uso y superficie | Añadir uso conocido y área positiva a P6.8. |
| P6.10 | Intensidad GEI + contexto + coordenadas | Añadir par de coordenadas observado a P6.9. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P6.1 | 28.329 | 21.532 | 21.532 | C2A | 21.532 | 6.797 | 76,01 % | 5.455 |
| P6.2 | 28.329 | 22.692 | 22.692 | C2A | 22.692 | 5.637 | 80,10 % | 130 |
| P6.3 | 28.329 | 22.514 | 22.514 | R2B | 22.514 | 5.815 | 79,47 % | 5.040 |
| P6.4 | 28.329 | 22.507 | 22.507 | R2B | 22.507 | 5.822 | 79,45 % | 5.047 |
| P6.5 | 28.329 | 21.536 | 21.536 | C2A | 21.536 | 6.793 | 76,02 % | 130 |
| P6.6 | 28.329 | 21.533 | 21.533 | R2B | 21.533 | 6.796 | 76,01 % | 5.040 |
| P6.7 | 28.329 | 21.526 | 21.526 | R2B | 21.526 | 6.803 | 75,99 % | 5.047 |
| P6.8 | 28.329 | 21.531 | 21.531 | R2B | 21.531 | 6.798 | 76,00 % | 130 |
| P6.9 | 28.329 | 21.531 | 21.531 | R2B | 21.531 | 6.798 | 76,00 % | 5.040 |
| P6.10 | 28.329 | 21.524 | 21.524 | R2B | 21.524 | 6.805 | 75,98 % | 5.047 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P6.1 | Falta Community Area | 308 | 308 |
| P6.1 | Falta Site EUI | 5.459 | 5.329 |
| P6.1 | Falta GEI total | 6.615 | 1.160 |
| P6.2 | Falta Community Area | 308 | 308 |
| P6.2 | Falta Site EUI | 5.459 | 5.329 |
| P6.3 | Falta Community Area | 308 | 308 |
| P6.3 | Falta Site EUI | 5.459 | 5.329 |
| P6.3 | Falta uso | 4.254 | 178 |
| P6.3 | Falta superficie | 2.225 | 0 |
| P6.3 | uso Not Available | 6 | 0 |
| P6.4 | Falta Community Area | 308 | 308 |
| P6.4 | Falta Site EUI | 5.459 | 5.329 |
| P6.4 | Falta uso | 4.254 | 178 |
| P6.4 | Falta superficie | 2.225 | 0 |
| P6.4 | uso Not Available | 6 | 0 |
| P6.4 | Falta Latitude | 15 | 7 |
| P6.4 | Falta Longitude | 15 | 0 |
| P6.5 | Falta Community Area | 308 | 308 |
| P6.5 | Falta GEI total | 6.615 | 6.485 |
| P6.6 | Falta Community Area | 308 | 308 |
| P6.6 | Falta GEI total | 6.615 | 6.485 |
| P6.6 | Falta uso | 4.254 | 3 |
| P6.6 | Falta superficie | 2.225 | 0 |
| P6.6 | uso Not Available | 6 | 0 |
| P6.7 | Falta Community Area | 308 | 308 |
| P6.7 | Falta GEI total | 6.615 | 6.485 |
| P6.7 | Falta uso | 4.254 | 3 |
| P6.7 | Falta superficie | 2.225 | 0 |
| P6.7 | uso Not Available | 6 | 0 |
| P6.7 | Falta Latitude | 15 | 7 |
| P6.7 | Falta Longitude | 15 | 0 |
| P6.8 | Falta Community Area | 308 | 308 |
| P6.8 | Falta intensidad GEI | 6.620 | 6.490 |
| P6.9 | Falta Community Area | 308 | 308 |
| P6.9 | Falta intensidad GEI | 6.620 | 6.490 |
| P6.9 | Falta uso | 4.254 | 0 |
| P6.9 | Falta superficie | 2.225 | 0 |
| P6.9 | uso Not Available | 6 | 0 |
| P6.10 | Falta Community Area | 308 | 308 |
| P6.10 | Falta intensidad GEI | 6.620 | 6.490 |
| P6.10 | Falta uso | 4.254 | 0 |
| P6.10 | Falta superficie | 2.225 | 0 |
| P6.10 | uso Not Available | 6 | 0 |
| P6.10 | Falta Latitude | 15 | 7 |
| P6.10 | Falta Longitude | 15 | 0 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P6.1 | P6.2 | P6.3 | P6.4 | P6.5 | P6.6 | P6.7 | P6.8 | P6.9 | P6.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2014 | 240/243 | 243/243 | 243/243 | 243/243 | 240/243 | 240/243 | 240/243 | 240/243 | 240/243 | 240/243 |
| 2015 | 1.511/1.521 | 1.521/1.521 | 1.521/1.521 | 1.521/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 |
| 2016 | 2.673/2.717 | 2.688/2.717 | 2.688/2.717 | 2.688/2.717 | 2.673/2.717 | 2.673/2.717 | 2.673/2.717 | 2.673/2.717 | 2.673/2.717 | 2.673/2.717 |
| 2017 | 2.745/2.797 | 2.761/2.797 | 2.761/2.797 | 2.761/2.797 | 2.745/2.797 | 2.745/2.797 | 2.745/2.797 | 2.744/2.797 | 2.744/2.797 | 2.744/2.797 |
| 2018 | 2.769/3.430 | 2.783/3.430 | 2.783/3.430 | 2.783/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 |
| 2019 | 1.196/3.438 | 2.243/3.438 | 2.065/3.438 | 2.065/3.438 | 1.199/3.438 | 1.196/3.438 | 1.196/3.438 | 1.195/3.438 | 1.195/3.438 | 1.195/3.438 |
| 2020 | 2.849/3.582 | 2.863/3.582 | 2.863/3.582 | 2.863/3.582 | 2.849/3.582 | 2.849/3.582 | 2.849/3.582 | 2.849/3.582 | 2.849/3.582 | 2.849/3.582 |
| 2021 | 2.508/3.550 | 2.525/3.550 | 2.525/3.550 | 2.525/3.550 | 2.508/3.550 | 2.508/3.550 | 2.508/3.550 | 2.508/3.550 | 2.508/3.550 | 2.508/3.550 |
| 2022 | 2.469/3.613 | 2.482/3.613 | 2.482/3.613 | 2.475/3.613 | 2.470/3.613 | 2.470/3.613 | 2.463/3.613 | 2.470/3.613 | 2.470/3.613 | 2.463/3.613 |
| 2023 | 2.572/3.438 | 2.583/3.438 | 2.583/3.438 | 2.583/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 |

| Tipo | P6.1 | P6.2 | P6.3 | P6.4 | P6.5 | P6.6 | P6.7 | P6.8 | P6.9 | P6.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| College/University | 770/796 | 778/796 | 778/796 | 778/796 | 770/796 | 770/796 | 770/796 | 769/796 | 769/796 | 769/796 |
| Hotel | 615/682 | 658/682 | 658/682 | 658/682 | 615/682 | 615/682 | 615/682 | 615/682 | 615/682 | 615/682 |
| K-12 School | 3.059/3.503 | 3.071/3.503 | 3.071/3.503 | 3.070/3.503 | 3.059/3.503 | 3.059/3.503 | 3.058/3.503 | 3.058/3.503 | 3.058/3.503 | 3.057/3.503 |
| Multifamily Housing | 10.403/11.278 | 11.023/11.278 | 11.023/11.278 | 11.020/11.278 | 10.404/11.278 | 10.404/11.278 | 10.401/11.278 | 10.404/11.278 | 10.404/11.278 | 10.401/11.278 |
| Office | 2.953/3.214 | 3.101/3.214 | 3.101/3.214 | 3.100/3.214 | 2.953/3.214 | 2.953/3.214 | 2.952/3.214 | 2.953/3.214 | 2.953/3.214 | 2.952/3.214 |
| Otros usos observados | 3.732/4.602 | 3.883/4.602 | 3.883/4.602 | 3.881/4.602 | 3.732/4.602 | 3.732/4.602 | 3.730/4.602 | 3.732/4.602 | 3.732/4.602 | 3.730/4.602 |
| Sin tipo | 0/4.254 | 178/4.254 | 0/4.254 | 0/4.254 | 3/4.254 | 0/4.254 | 0/4.254 | 0/4.254 | 0/4.254 | 0/4.254 |

| Estado | P6.1 | P6.2 | P6.3 | P6.4 | P6.5 | P6.6 | P6.7 | P6.8 | P6.9 | P6.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Exempt | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 | 2/957 |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 |
| Not Submitted | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 |
| Submitted | 16.165/17.572 | 17.298/17.572 | 17.120/17.572 | 17.120/17.572 | 16.168/17.572 | 16.165/17.572 | 16.165/17.572 | 16.163/17.572 | 16.163/17.572 | 16.163/17.572 |
| Submitted Data | 5.315/5.621 | 5.342/5.621 | 5.342/5.621 | 5.335/5.621 | 5.316/5.621 | 5.316/5.621 | 5.309/5.621 | 5.316/5.621 | 5.316/5.621 | 5.309/5.621 |

| Rango de superficie (pies²) | P6.1 | P6.2 | P6.3 | P6.4 | P6.5 | P6.6 | P6.7 | P6.8 | P6.9 | P6.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (0; 50.000] | — | — | 172/339 | 172/339 | — | 169/339 | 169/339 | — | 169/339 | 169/339 |
| (100.000; 200.000] | — | — | 6.058/6.961 | 6.055/6.961 | — | 5.841/6.961 | 5.838/6.961 | — | 5.841/6.961 | 5.838/6.961 |
| (200.000; 500.000] | — | — | 5.215/5.717 | 5.214/5.717 | — | 4.941/5.717 | 4.940/5.717 | — | 4.941/5.717 | 4.940/5.717 |
| (50.000; 100.000] | — | — | 8.258/10.120 | 8.256/10.120 | — | 7.947/10.120 | 7.945/10.120 | — | 7.945/10.120 | 7.943/10.120 |
| >500.000 | — | — | 2.811/2.967 | 2.810/2.967 | — | 2.635/2.967 | 2.634/2.967 | — | 2.635/2.967 | 2.634/2.967 |
| Sin superficie | — | — | 0/2.225 | 0/2.225 | — | 0/2.225 | 0/2.225 | — | 0/2.225 | 0/2.225 |

| Etiqueta comunitaria exacta | P6.1 | P6.2 | P6.3 | P6.4 | P6.5 | P6.6 | P6.7 | P6.8 | P6.9 | P6.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HYDE PARK | 707/813 | 746/813 | 740/813 | 740/813 | 707/813 | 707/813 | 707/813 | 707/813 | 707/813 | 707/813 |
| LAKE VIEW | 1.076/1.274 | 1.135/1.274 | 1.118/1.274 | 1.118/1.274 | 1.076/1.274 | 1.076/1.274 | 1.076/1.274 | 1.076/1.274 | 1.076/1.274 | 1.076/1.274 |
| LINCOLN PARK | 818/990 | 880/990 | 851/990 | 851/990 | 818/990 | 818/990 | 818/990 | 818/990 | 818/990 | 818/990 |
| LOOP | 2.209/2.670 | 2.397/2.670 | 2.380/2.670 | 2.380/2.670 | 2.209/2.670 | 2.209/2.670 | 2.209/2.670 | 2.209/2.670 | 2.209/2.670 | 2.209/2.670 |
| NEAR NORTH SIDE | 3.167/3.746 | 3.430/3.746 | 3.408/3.746 | 3.408/3.746 | 3.167/3.746 | 3.167/3.746 | 3.167/3.746 | 3.167/3.746 | 3.167/3.746 | 3.167/3.746 |
| NEAR WEST SIDE | 1.487/1.821 | 1.584/1.821 | 1.568/1.821 | 1.566/1.821 | 1.487/1.821 | 1.487/1.821 | 1.485/1.821 | 1.487/1.821 | 1.487/1.821 | 1.485/1.821 |
| Near North Side | 674/810 | 694/810 | 691/810 | 691/810 | 674/810 | 674/810 | 674/810 | 674/810 | 674/810 | 674/810 |
| Otras etiquetas exactas | 10.822/15.137 | 11.214/15.137 | 11.154/15.137 | 11.149/15.137 | 10.825/15.137 | 10.822/15.137 | 10.817/15.137 | 10.820/15.137 | 10.820/15.137 | 10.815/15.137 |
| Sin etiqueta | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 | 0/308 |
| UPTOWN | 572/760 | 612/760 | 604/760 | 604/760 | 573/760 | 573/760 | 573/760 | 573/760 | 573/760 | 573/760 |

</details>

## P8 · Año constructivo, uso y tamaño

Unidad propiedad-año, 2014–2023. `Year Built` puede corresponder a construcción o renovación integral; su consistencia temporal no distingue ambas. Se separan faltantes, año no positivo o futuro, superficie no positiva y magnitudes negativas o iguales a cero. Para campus se usa `# of Buildings > 1` solo como señal observada; un recuento ausente o no positivo no permite clasificar y no se descartó automáticamente. Examinar ese sesgo antes de atribuir diferencias a edad o tamaño. No se calcularon edad, cohortes, logaritmos, heatmaps ni correlaciones.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P8.1 | Año constructivo coherente | Año constructivo observado, >0 y no posterior al año de referencia. No se calcula la edad. |
| P8.2 | Conjunto energético con GEI total | Añadir uso conocido, área positiva y Site EUI y GEI total observados no negativos. |
| P8.3 | Conjunto energético positivo con GEI total | Como P8.2 pero EUI y GEI total positivos; sensibilidad para un eventual logaritmo, no exclusión general. |
| P8.4 | Conjunto energético con Intensidad GEI | Como P8.2, sustituyendo GEI total por intensidad GEI de origen. |
| P8.5 | Conjunto energético positivo con Intensidad GEI | Como P8.4 pero EUI e intensidad GEI positivas. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P8.1 | 28.329 | 23.297 | 23.297 | C2A | 23.297 | 5.032 | 82,24 % | 0 |
| P8.2 | 28.329 | 21.705 | 21.705 | C2A | 21.705 | 6.624 | 76,62 % | 5.636 |
| P8.3 | 28.329 | 21.705 | 21.705 | R2B | 21.705 | 6.624 | 76,62 % | 5.637 |
| P8.4 | 28.329 | 21.703 | 21.703 | C2A | 21.703 | 6.626 | 76,61 % | 5.636 |
| P8.5 | 28.329 | 21.703 | 21.703 | R2B | 21.702 | 6.627 | 76,61 % | 5.637 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P8.1 | Falta Year Built | 5.032 | 5.032 |
| P8.2 | Falta Year Built | 5.032 | 5.032 |
| P8.2 | Falta uso | 4.254 | 3 |
| P8.2 | Falta superficie | 2.225 | 0 |
| P8.2 | Falta Site EUI | 5.459 | 607 |
| P8.2 | Falta GEI total | 6.615 | 982 |
| P8.2 | uso Not Available | 6 | 0 |
| P8.3 | Falta Year Built | 5.032 | 5.032 |
| P8.3 | Falta uso | 4.254 | 3 |
| P8.3 | Falta superficie | 2.225 | 0 |
| P8.3 | Falta Site EUI | 5.459 | 607 |
| P8.3 | Falta GEI total | 6.615 | 982 |
| P8.3 | uso Not Available | 6 | 0 |
| P8.3 | GEI total cero | 1 | 0 |
| P8.4 | Falta Year Built | 5.032 | 5.032 |
| P8.4 | Falta uso | 4.254 | 3 |
| P8.4 | Falta superficie | 2.225 | 0 |
| P8.4 | Falta Site EUI | 5.459 | 607 |
| P8.4 | Falta intensidad GEI | 6.620 | 984 |
| P8.4 | uso Not Available | 6 | 0 |
| P8.5 | Falta Year Built | 5.032 | 5.032 |
| P8.5 | Falta uso | 4.254 | 3 |
| P8.5 | Falta superficie | 2.225 | 0 |
| P8.5 | Falta Site EUI | 5.459 | 607 |
| P8.5 | Falta intensidad GEI | 6.620 | 984 |
| P8.5 | uso Not Available | 6 | 0 |
| P8.5 | intensidad GEI cero | 2 | 1 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P8.1 | P8.2 | P8.3 | P8.4 | P8.5 |
| --- | --- | --- | --- | --- | --- |
| 2014 | 243/243 | 240/243 | 240/243 | 240/243 | 240/243 |
| 2015 | 1.521/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 |
| 2016 | 2.712/2.717 | 2.668/2.717 | 2.668/2.717 | 2.668/2.717 | 2.668/2.717 |
| 2017 | 2.797/2.797 | 2.745/2.797 | 2.745/2.797 | 2.744/2.797 | 2.744/2.797 |
| 2018 | 2.813/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 |
| 2019 | 2.080/3.438 | 1.196/3.438 | 1.196/3.438 | 1.195/3.438 | 1.195/3.438 |
| 2020 | 2.939/3.582 | 2.896/3.582 | 2.896/3.582 | 2.896/3.582 | 2.895/3.582 |
| 2021 | 3.024/3.550 | 2.559/3.550 | 2.559/3.550 | 2.559/3.550 | 2.559/3.550 |
| 2022 | 2.584/3.613 | 2.549/3.613 | 2.549/3.613 | 2.549/3.613 | 2.549/3.613 |
| 2023 | 2.584/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 |

| Tipo | P8.1 | P8.2 | P8.3 | P8.4 | P8.5 |
| --- | --- | --- | --- | --- | --- |
| College/University | 793/796 | 770/796 | 770/796 | 769/796 | 768/796 |
| Hotel | 677/682 | 615/682 | 615/682 | 615/682 | 615/682 |
| K-12 School | 3.324/3.503 | 3.094/3.503 | 3.094/3.503 | 3.093/3.503 | 3.093/3.503 |
| Multifamily Housing | 11.275/11.278 | 10.511/11.278 | 10.511/11.278 | 10.511/11.278 | 10.511/11.278 |
| Office | 3.181/3.214 | 2.974/3.214 | 2.974/3.214 | 2.974/3.214 | 2.974/3.214 |
| Otros usos observados | 4.044/4.602 | 3.741/4.602 | 3.741/4.602 | 3.741/4.602 | 3.741/4.602 |
| Sin tipo | 3/4.254 | 0/4.254 | 0/4.254 | 0/4.254 | 0/4.254 |

| Estado | P8.1 | P8.2 | P8.3 | P8.4 | P8.5 |
| --- | --- | --- | --- | --- | --- |
| Exempt | 214/957 | 3/957 | 3/957 | 3/957 | 3/957 |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 0/312 | 0/312 |
| Not Submitted | 263/3.867 | 50/3.867 | 50/3.867 | 50/3.867 | 50/3.867 |
| Submitted | 17.309/17.572 | 16.211/17.572 | 16.211/17.572 | 16.209/17.572 | 16.209/17.572 |
| Submitted Data | 5.511/5.621 | 5.441/5.621 | 5.441/5.621 | 5.441/5.621 | 5.440/5.621 |

| Rango de superficie (pies²) | P8.1 | P8.2 | P8.3 | P8.4 | P8.5 |
| --- | --- | --- | --- | --- | --- |
| (0; 50.000] | — | 171/339 | 171/339 | 171/339 | 171/339 |
| (100.000; 200.000] | — | 5.890/6.961 | 5.890/6.961 | 5.890/6.961 | 5.890/6.961 |
| (200.000; 500.000] | — | 4.964/5.717 | 4.964/5.717 | 4.964/5.717 | 4.964/5.717 |
| (50.000; 100.000] | — | 8.032/10.120 | 8.032/10.120 | 8.030/10.120 | 8.029/10.120 |
| >500.000 | — | 2.648/2.967 | 2.648/2.967 | 2.648/2.967 | 2.648/2.967 |
| Sin superficie | — | 0/2.225 | 0/2.225 | 0/2.225 | 0/2.225 |

| Número de edificios informado | P8.1 | P8.2 | P8.3 | P8.4 | P8.5 |
| --- | --- | --- | --- | --- | --- |
| 1 edificio | 21.171/21.793 | 19.686/21.793 | 19.686/21.793 | 19.684/21.793 | 19.683/21.793 |
| Más de 1 edificio | 2.047/2.047 | 1.956/2.047 | 1.956/2.047 | 1.956/2.047 | 1.956/2.047 |
| Recuento no positivo | 35/35 | 30/35 | 30/35 | 30/35 | 30/35 |
| Sin dato | 44/4.454 | 33/4.454 | 33/4.454 | 33/4.454 | 33/4.454 |

</details>

## P9 · Emisiones y disponibilidad longitudinal

Filas propiedad-año para P9.1–P9.3; propiedades (ID con fila en algún año 2014–2023) para P9.4–P9.6. GEI total, no intensidad M4, es la entrada prevista para concentración. Ningún año con GEI faltante se convierte en cero o en «salida del grupo». GEI en ≥2 años o en un par consecutivo mide disponibilidad, no pertenencia recurrente a grandes emisores. No se calcularon acumulados, ABC ni permanencia. Diferencias de cobertura anual pueden sesgar comparaciones y no se corrigen ajustando el denominador sin reportarlo.

| Esc. | Alternativa | Predicado C no aprobado |
| --- | --- | --- |
| P9.1 | GEI total no negativo | GEI total observado y no negativo. Base de disponibilidad anual; no se calcula concentración. |
| P9.2 | GEI total positivo | GEI total estrictamente positivo, solo como alternativa. Mantener cero observado en la base. |
| P9.3 | Composición con uso y área | GEI total no negativo, uso conocido y etiqueta comunitaria observada para composición; no condiciona el denominador de concentración. |
| P9.4 | ID con dos o más años no negativos | Al menos dos años con GEI observado y no negativo, no necesariamente consecutivos. Base: 3.852 ID del período. |
| P9.5 | ID con dos o más años positivos | Al menos dos años con GEI positivo. A/B de esta prueba: presencia y no negatividad en ≥2 años. |
| P9.6 | ID con al menos un par positivo | Al menos un par de años consecutivos con GEI positivo en ambos. A/B de este escenario: ≥1 par observado / no negativo. No es permanencia entre grandes emisores. |

| Esc. | Base | A | B | Origen A/B | C simulada | No C | C / base | ≥2 motivos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P9.1 | 28.329 | 21.714 | 21.714 | C2A | 21.714 | 6.615 | 76,65 % | 0 |
| P9.2 | 28.329 | 21.714 | 21.714 | R2B | 21.713 | 6.616 | 76,65 % | 0 |
| P9.3 | 28.329 | 21.533 | 21.533 | C2A | 21.533 | 6.796 | 76,01 % | 4.261 |
| P9.4 | 3.852 | 3.241 | 3.241 | C2A | 3.241 | 611 | 84,14 % | 158 |
| P9.5 | 3.852 | 3.241 | 3.241 | R2B | 3.241 | 611 | 84,14 % | 158 |
| P9.6 | 3.852 | 3.183 | 3.183 | R2B | 3.183 | 669 | 82,63 % | 159 |

<details>
<summary>Motivos: bruto, exclusivo y orden de atribución</summary>

| Esc. | Motivo en orden (se omiten filas 0/0) | Bruto | Exclusivo |
| --- | --- | --- | --- |
| P9.1 | Falta GEI total | 6.615 | 6.615 |
| P9.2 | Falta GEI total | 6.615 | 6.615 |
| P9.2 | GEI total cero | 1 | 1 |
| P9.3 | Falta GEI total | 6.615 | 6.615 |
| P9.3 | Falta uso | 4.254 | 3 |
| P9.3 | Falta Community Area | 308 | 178 |
| P9.3 | uso Not Available | 6 | 0 |
| P9.4 | Menos de dos filas disponibles | 158 | 158 |
| P9.4 | Menos de dos GEI observados | 611 | 453 |
| P9.5 | Menos de dos filas disponibles | 158 | 158 |
| P9.5 | Menos de dos GEI observados | 611 | 453 |
| P9.6 | Sin par con dos filas | 159 | 159 |
| P9.6 | Sin par con dos GEI observados | 669 | 510 |

</details>

<details>
<summary>Cobertura C/base por año, tipo, estado y desgloses pertinentes</summary>


| Año de referencia | P9.1 | P9.2 | P9.3 | P9.4 | P9.5 | P9.6 |
| --- | --- | --- | --- | --- | --- | --- |
| 2014 | 240/243 | 240/243 | 240/243 | — | — | — |
| 2015 | 1.511/1.521 | 1.511/1.521 | 1.511/1.521 | — | — | — |
| 2016 | 2.673/2.717 | 2.673/2.717 | 2.673/2.717 | — | — | — |
| 2017 | 2.745/2.797 | 2.745/2.797 | 2.745/2.797 | — | — | — |
| 2018 | 2.769/3.430 | 2.769/3.430 | 2.769/3.430 | — | — | — |
| 2019 | 1.199/3.438 | 1.199/3.438 | 1.196/3.438 | — | — | — |
| 2020 | 2.896/3.582 | 2.896/3.582 | 2.849/3.582 | — | — | — |
| 2021 | 2.559/3.550 | 2.559/3.550 | 2.508/3.550 | — | — | — |
| 2022 | 2.550/3.613 | 2.549/3.613 | 2.470/3.613 | — | — | — |
| 2023 | 2.572/3.438 | 2.572/3.438 | 2.572/3.438 | — | — | — |

| Tipo | P9.1 | P9.2 | P9.3 | P9.4 | P9.5 | P9.6 |
| --- | --- | --- | --- | --- | --- | --- |
| College/University | 770/796 | 770/796 | 770/796 | 87/87 | 87/87 | 87/87 |
| Hotel | 615/682 | 615/682 | 615/682 | 78/81 | 78/81 | 75/81 |
| K-12 School | 3.096/3.503 | 3.096/3.503 | 3.059/3.503 | 438/528 | 438/528 | 414/528 |
| Multifamily Housing | 10.515/11.278 | 10.514/11.278 | 10.404/11.278 | 1.311/1.355 | 1.311/1.355 | 1.303/1.355 |
| Office | 2.974/3.214 | 2.974/3.214 | 2.953/3.214 | 352/365 | 352/365 | 348/365 |
| Otros usos observados | 3.741/4.602 | 3.741/4.602 | 3.732/4.602 | 673/944 | 673/944 | 659/944 |
| Sin tipo | 3/4.254 | 3/4.254 | 0/4.254 | 16/78 | 16/78 | 16/78 |
| Sin fila 2023 | — | — | — | 286/414 | 286/414 | 281/414 |

| Estado | P9.1 | P9.2 | P9.3 | P9.4 | P9.5 | P9.6 |
| --- | --- | --- | --- | --- | --- | --- |
| Exempt | 3/957 | 3/957 | 2/957 | — | — | — |
| Not Covered 2024 | 0/312 | 0/312 | 0/312 | 117/312 | 117/312 | 99/312 |
| Not Submitted | 50/3.867 | 50/3.867 | 50/3.867 | 322/542 | 322/542 | 311/542 |
| Submitted | 16.219/17.572 | 16.219/17.572 | 16.165/17.572 | 2.516/2.584 | 2.516/2.584 | 2.492/2.584 |
| Submitted Data | 5.442/5.621 | 5.441/5.621 | 5.316/5.621 | — | — | — |
| Sin fila 2023 | — | — | — | 286/414 | 286/414 | 281/414 |

| Etiqueta comunitaria exacta | P9.1 | P9.2 | P9.3 | P9.4 | P9.5 | P9.6 |
| --- | --- | --- | --- | --- | --- | --- |
| HYDE PARK | — | — | 707/813 | — | — | — |
| LAKE VIEW | — | — | 1.076/1.274 | — | — | — |
| LINCOLN PARK | — | — | 818/990 | — | — | — |
| LOOP | — | — | 2.209/2.670 | — | — | — |
| NEAR NORTH SIDE | — | — | 3.167/3.746 | — | — | — |
| NEAR WEST SIDE | — | — | 1.487/1.821 | — | — | — |
| Near North Side | — | — | 674/810 | — | — | — |
| Otras etiquetas exactas | — | — | 10.822/15.137 | — | — | — |
| Sin etiqueta | — | — | 0/308 | — | — | — |
| UPTOWN | — | — | 573/760 | — | — | — |

</details>


## Detalles de reproducibilidad

### P1/P5 · Tamaño de los grupos, sin rankings

Para P1.1 y P5.4 se cuentan filas por año × uso literal × rango de superficie. Como no hay duplicados `ID + Data Year`, n es también el número de propiedades del grupo en ese año. Los mínimos de 10, 20 y 30 solo muestran sensibilidad: no se calculó M2 ni se eligió un umbral.

| Escenario positivo | Estratos | Con 1 fila | Mediana n | Máximo n | ≥10 grupos / filas | ≥20 grupos / filas | ≥30 grupos / filas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | 1.111 | 380 | 2 | 518 | 259 / 20.488 | 159 / 19.134 | 124 / 18.279 |
| P5 | 1.085 | 370 | 2 | 512 | 248 / 19.408 | 156 / 18.183 | 122 / 17.367 |

| Año | P1 grupos / filas | P5 grupos / filas |
| --- | --- | --- |
| 2014 | 27 / 243 | 27 / 230 |
| 2015 | 117 / 1.521 | 115 / 1.504 |
| 2016 | 124 / 2.688 | 122 / 2.658 |
| 2017 | 123 / 2.761 | 120 / 2.716 |
| 2018 | 123 / 2.783 | 121 / 2.727 |
| 2019 | 116 / 2.065 | 102 / 1.182 |
| 2020 | 123 / 2.910 | 120 / 2.880 |
| 2021 | 120 / 2.576 | 120 / 2.553 |
| 2022 | 120 / 2.562 | 120 / 2.549 |
| 2023 | 118 / 2.583 | 118 / 2.582 |

### P2 · Faltantes por campo

Cada cifra es número de celdas ausentes dentro de su grupo, no porcentaje. Los encabezados indican los denominadores. Un cero en la tabla significa **cero faltantes para ese campo**, no un valor imputado. Para desagregar el bloque de otros usos, repetir la misma suma con `Primary Property Type` literal y `dropna=False`.

| Campo | Faltantes globales |
| --- | --- |
| Data Year | 0 |
| ID | 0 |
| Property Name | 2.963 |
| Reporting Status | 0 |
| Address | 0 |
| ZIP Code | 1.321 |
| Chicago Energy Rating | 8.923 |
| Exempt From Chicago Energy Rating | 10.363 |
| Community Area | 308 |
| Primary Property Type | 4.254 |
| Gross Floor Area - Buildings (sq ft) | 2.225 |
| Year Built | 5.032 |
| # of Buildings | 4.454 |
| Water Use (kGal) | 24.280 |
| ENERGY STAR Score | 8.692 |
| Electricity Use (kBtu) | 5.316 |
| Natural Gas Use (kBtu) | 6.794 |
| District Steam Use (kBtu) | 22.569 |
| District Chilled Water Use (kBtu) | 22.407 |
| All Other Fuel Use (kBtu) | 28.247 |
| Site EUI (kBtu/sq ft) | 5.459 |
| Source EUI (kBtu/sq ft) | 6.318 |
| Weather Normalized Site EUI (kBtu/sq ft) | 6.569 |
| Weather Normalized Source EUI (kBtu/sq ft) | 7.929 |
| Total GHG Emissions (Metric Tons CO2e) | 6.615 |
| GHG Intensity (kg CO2e/sq ft) | 6.620 |
| Latitude | 15 |
| Longitude | 15 |
| Location | 15 |
| Row_ID | 0 |

<details>
<summary>Faltantes por cada campo y año</summary>

| Campo | 2014 (243) | 2015 (1.521) | 2016 (2.717) | 2017 (2.797) | 2018 (3.430) | 2019 (3.438) | 2020 (3.582) | 2021 (3.550) | 2022 (3.613) | 2023 (3.438) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Data Year | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ID | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Property Name | 0 | 0 | 0 | 0 | 52 | 38 | 1.103 | 331 | 1.146 | 293 |
| Reporting Status | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Address | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZIP Code | 0 | 0 | 0 | 0 | 0 | 1.180 | 44 | 43 | 54 | 0 |
| Chicago Energy Rating | 243 | 1.521 | 2.717 | 2.797 | 322 | 215 | 174 | 296 | 285 | 353 |
| Exempt From Chicago Energy Rating | 243 | 1.521 | 2.717 | 2.797 | 0 | 0 | 0 | 0 | 0 | 3.085 |
| Community Area | 0 | 0 | 0 | 0 | 0 | 9 | 82 | 78 | 139 | 0 |
| Primary Property Type | 0 | 0 | 0 | 0 | 617 | 1.361 | 643 | 526 | 1.029 | 78 |
| Gross Floor Area - Buildings (sq ft) | 0 | 0 | 0 | 0 | 0 | 1.361 | 3 | 2 | 5 | 854 |
| Year Built | 0 | 0 | 5 | 0 | 617 | 1.358 | 643 | 526 | 1.029 | 854 |
| # of Buildings | 0 | 0 | 0 | 0 | 0 | 1.370 | 660 | 526 | 1.044 | 854 |
| Water Use (kGal) | 243 | 1.521 | 2.717 | 2.797 | 342 | 3.123 | 3.582 | 3.550 | 3.613 | 2.792 |
| ENERGY STAR Score | 43 | 321 | 417 | 408 | 1.045 | 1.545 | 1.055 | 1.309 | 1.362 | 1.187 |
| Electricity Use (kBtu) | 0 | 0 | 26 | 34 | 640 | 1.193 | 669 | 855 | 1.045 | 854 |
| Natural Gas Use (kBtu) | 72 | 183 | 239 | 257 | 874 | 1.373 | 887 | 855 | 1.037 | 1.017 |
| District Steam Use (kBtu) | 231 | 1.461 | 2.650 | 2.731 | 3.348 | 3.361 | 3.516 | 855 | 1.029 | 3.387 |
| District Chilled Water Use (kBtu) | 212 | 1.446 | 2.629 | 2.703 | 3.331 | 3.363 | 3.486 | 855 | 1.029 | 3.353 |
| All Other Fuel Use (kBtu) | 228 | 1.502 | 2.700 | 2.781 | 3.415 | 3.438 | 3.582 | 3.550 | 3.613 | 3.438 |
| Site EUI (kBtu/sq ft) | 0 | 0 | 29 | 36 | 647 | 1.195 | 672 | 974 | 1.051 | 855 |
| Source EUI (kBtu/sq ft) | 0 | 0 | 29 | 36 | 647 | 2.054 | 672 | 974 | 1.051 | 855 |
| Weather Normalized Site EUI (kBtu/sq ft) | 13 | 17 | 59 | 81 | 703 | 2.078 | 702 | 997 | 1.064 | 855 |
| Weather Normalized Source EUI (kBtu/sq ft) | 13 | 17 | 59 | 81 | 703 | 3.438 | 702 | 997 | 1.064 | 855 |
| Total GHG Emissions (Metric Tons CO2e) | 3 | 10 | 44 | 52 | 661 | 2.239 | 686 | 991 | 1.063 | 866 |
| GHG Intensity (kg CO2e/sq ft) | 3 | 10 | 44 | 53 | 661 | 2.243 | 686 | 991 | 1.063 | 866 |
| Latitude | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 11 | 0 |
| Longitude | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 11 | 0 |
| Location | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 11 | 0 |
| Row_ID | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Faltantes por cada campo y uso (grupos de presentación)</summary>

| Campo | College/University (796) | Hotel (682) | K-12 School (3.503) | Multifamily Housing (11.278) | Office (3.214) | Otros usos observados (4.602) | Sin tipo (4.254) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Data Year | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ID | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Property Name | 12 | 27 | 11 | 1.277 | 63 | 395 | 1.178 |
| Reporting Status | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Address | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ZIP Code | 0 | 0 | 0 | 57 | 3 | 9 | 1.252 |
| Chicago Energy Rating | 284 | 219 | 1.565 | 3.116 | 1.212 | 1.720 | 807 |
| Exempt From Chicago Energy Rating | 349 | 296 | 1.586 | 4.400 | 1.487 | 2.191 | 54 |
| Community Area | 0 | 0 | 37 | 113 | 22 | 10 | 126 |
| Primary Property Type | 0 | 0 | 0 | 0 | 0 | 0 | 4.254 |
| Gross Floor Area - Buildings (sq ft) | 3 | 5 | 177 | 0 | 33 | 558 | 1.449 |
| Year Built | 3 | 5 | 179 | 3 | 33 | 558 | 4.251 |
| # of Buildings | 9 | 7 | 180 | 12 | 33 | 579 | 3.634 |
| Water Use (kGal) | 670 | 538 | 3.146 | 9.558 | 2.716 | 3.925 | 3.727 |
| ENERGY STAR Score | 796 | 55 | 403 | 455 | 322 | 2.544 | 4.117 |
| Electricity Use (kBtu) | 17 | 17 | 401 | 110 | 80 | 677 | 4.014 |
| Natural Gas Use (kBtu) | 109 | 29 | 452 | 388 | 756 | 1.041 | 4.019 |
| District Steam Use (kBtu) | 520 | 525 | 2.850 | 8.486 | 2.474 | 3.519 | 4.195 |
| District Chilled Water Use (kBtu) | 548 | 464 | 2.850 | 8.426 | 2.290 | 3.635 | 4.194 |
| All Other Fuel Use (kBtu) | 795 | 674 | 3.503 | 11.275 | 3.153 | 4.593 | 4.254 |
| Site EUI (kBtu/sq ft) | 18 | 24 | 395 | 144 | 92 | 710 | 4.076 |
| Source EUI (kBtu/sq ft) | 26 | 49 | 406 | 693 | 227 | 841 | 4.076 |
| Weather Normalized Site EUI (kBtu/sq ft) | 62 | 56 | 417 | 761 | 281 | 916 | 4.076 |
| Weather Normalized Source EUI (kBtu/sq ft) | 109 | 96 | 442 | 1.374 | 450 | 1.204 | 4.254 |
| Total GHG Emissions (Metric Tons CO2e) | 26 | 67 | 407 | 763 | 240 | 861 | 4.251 |
| GHG Intensity (kg CO2e/sq ft) | 27 | 67 | 408 | 763 | 240 | 861 | 4.254 |
| Latitude | 0 | 0 | 1 | 3 | 1 | 2 | 8 |
| Longitude | 0 | 0 | 1 | 3 | 1 | 2 | 8 |
| Location | 0 | 0 | 1 | 3 | 1 | 2 | 8 |
| Row_ID | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

<details>
<summary>Faltantes por cada campo y estado reportado</summary>

| Campo | Exempt (957) | Not Covered 2024 (312) | Not Submitted (3.867) | Submitted (17.572) | Submitted Data (5.621) |
| --- | --- | --- | --- | --- | --- |
| Data Year | 0 | 0 | 0 | 0 | 0 |
| ID | 0 | 0 | 0 | 0 | 0 |
| Property Name | 187 | 77 | 1.089 | 34 | 1.576 |
| Reporting Status | 0 | 0 | 0 | 0 | 0 |
| Address | 0 | 0 | 0 | 0 | 0 |
| ZIP Code | 95 | 0 | 1.132 | 45 | 49 |
| Chicago Energy Rating | 953 | 312 | 4 | 7.551 | 103 |
| Exempt From Chicago Energy Rating | 0 | 0 | 542 | 9.821 | 0 |
| Community Area | 35 | 0 | 87 | 52 | 134 |
| Primary Property Type | 743 | 24 | 3.116 | 261 | 110 |
| Gross Floor Area - Buildings (sq ft) | 82 | 312 | 1.629 | 202 | 0 |
| Year Built | 743 | 312 | 3.604 | 263 | 110 |
| # of Buildings | 470 | 312 | 3.260 | 270 | 142 |
| Water Use (kGal) | 738 | 312 | 3.498 | 14.111 | 5.621 |
| ENERGY STAR Score | 955 | 312 | 3.842 | 2.737 | 846 |
| Electricity Use (kBtu) | 954 | 312 | 3.811 | 95 | 144 |
| Natural Gas Use (kBtu) | 954 | 312 | 3.828 | 1.346 | 354 |
| District Steam Use (kBtu) | 949 | 312 | 3.854 | 14.475 | 2.979 |
| District Chilled Water Use (kBtu) | 949 | 312 | 3.860 | 14.337 | 2.949 |
| All Other Fuel Use (kBtu) | 957 | 312 | 3.867 | 17.490 | 5.621 |
| Site EUI (kBtu/sq ft) | 954 | 312 | 3.817 | 223 | 153 |
| Source EUI (kBtu/sq ft) | 954 | 312 | 3.817 | 1.082 | 153 |
| Weather Normalized Site EUI (kBtu/sq ft) | 954 | 312 | 3.839 | 1.268 | 196 |
| Weather Normalized Source EUI (kBtu/sq ft) | 954 | 312 | 3.839 | 2.628 | 196 |
| Total GHG Emissions (Metric Tons CO2e) | 954 | 312 | 3.817 | 1.353 | 179 |
| GHG Intensity (kg CO2e/sq ft) | 954 | 312 | 3.817 | 1.358 | 179 |
| Latitude | 1 | 0 | 7 | 0 | 7 |
| Longitude | 1 | 0 | 7 | 0 | 7 |
| Location | 1 | 0 | 7 | 0 | 7 |
| Row_ID | 0 | 0 | 0 | 0 | 0 |

</details>

### P9 · Ventanas adyacentes (ID × par)

Cada base es la unión de ID con alguna fila en la ventana; no es un conteo de propiedades nuevas o reincidentes. Una fila posterior faltante y una fila presente sin GEI no equivalen a que la propiedad dejó de emitir. Esta tabla complementa los recuentos longitudinales por ID de P9.4–P9.6.

| Par de años | Base (unión ID) | Ambas filas | A: GEI en ambos | B: no negativo | C: positivo |
| --- | --- | --- | --- | --- | --- |
| 2014–2015 | 1.530 | 234 | 230 | 230 | 230 |
| 2015–2016 | 2.777 | 1.461 | 1.436 | 1.436 | 1.436 |
| 2016–2017 | 2.885 | 2.629 | 2.570 | 2.570 | 2.570 |
| 2017–2018 | 3.456 | 2.771 | 2.586 | 2.586 | 2.586 |
| 2018–2019 | 3.495 | 3.373 | 1.110 | 1.110 | 1.110 |
| 2019–2020 | 3.620 | 3.400 | 1.101 | 1.101 | 1.101 |
| 2020–2021 | 3.582 | 3.550 | 2.434 | 2.434 | 2.434 |
| 2021–2022 | 3.620 | 3.543 | 2.294 | 2.294 | 2.293 |
| 2022–2023 | 3.721 | 3.330 | 2.262 | 2.262 | 2.261 |

### Cómo repetir la medición sin archivos auxiliares

1. Desde la raíz, en una sesión temporal de Python, leer el notebook como JSON y ejecutar, en el mismo espacio de nombres, el `source` de las celdas 2, 4 y 6 en ese orden (numeración desde 1). Usar `datos` como base tipada; no escribir sobre ella. Verificar los hashes y claves antes de agrupar.
2. Construir los requisitos A, B y C de la tabla con comparaciones de pandas. Las comparaciones nulas no pasan; registrar `isna()` **por separado**, y después los valores observados que fallan un control. A = campos presentes del escenario; B = A más el control técnico especificado; C = máscara candidata completa. Para controles de signo o rango, el motivo bruto cuenta la anomalía observada aun si falta otro campo en la fila.
3. Ordenar los motivos como en el apéndice: faltantes de los campos del escenario, controles técnicos y requisitos adicionales. Contar `motivo.sum()`, `(motivo & pendiente).sum()` y actualizar `pendiente &= ~motivo` sobre la misma base. Contar `masks.sum(axis=1) >= 2` para solapamientos. Comprobar que `union(motivos) == ~C` y que los exclusivos suman `base - C.sum()`. Agrupar `base=1` y `C` por cada eje para obtener cobertura y comprobar sus subtotales. En P2 agrupar la matriz `datos.isna()` y sumar cada columna; el registro de aplicabilidad es separado. En P6 usar la etiqueta literal para agrupar y `str.upper().nunique()` solo para diagnosticar variantes.
4. Para P9 longitudinal: pivotar por `ID` y `Data Year`; una matriz marca las filas existentes y otra conserva el GEI. Aplicar `notna`, `>=0` y `>0` por separado y convertir los indeterminados de comparación en falso. Para ≥2 años, sumar por ID; para pares exigir las dos condiciones en años uno tras otro y contar tanto el total de pares como los ID con alguna ventana. Las razones jerárquicas son falta de filas suficientes, falta de GEI observado, falta de valores técnicamente aceptables pese a presencia y ausencia de positividad pese a B.
5. Validar identidad de la base antes y después: **28.329 × 30**, **197.703 ausencias en las mismas posiciones**, 20 conversiones de C2A y claves `ID`, `Row_ID`, año preservadas, sin duplicados de `ID + Data Year` ni de `Row_ID`. La huella de valores tipados coincide con la del piloto anterior y no varía tras las mediciones. No se ejecutó ninguna imputación, eliminación, exportación ni recodificación.

## Qué decidir y cómo continuar en C2B-R3

| Pregunta | Presentar al Grupo 3 para decisión | Requiere investigación o justificación adicional |
| --- | --- | --- |
| P1 | Definir indicador, estratos y mínimo de pares; conservar extremos válidos. | Justificar el corte >0,5 si se propone operativo. Probar sesgo por tipos raros y tamaños. |
| P2 | Mantener el universo completo y denominar aplicabilidad por campo, año y estado; mostrar faltantes aparte de ceros. | Confirmar qué ausencia es de esquema o de cobertura; completitud no comprueba confiabilidad. No proponer puntaje sin criterio. |
| P3 | Elegir contraste por pares o triple y requisitos de uso y superficie. | Evaluar selección por score ausente; no interpretar la cobertura como relación entre variables. |
| P5 | Exigir ambas EUI en la misma fila, conservar los mismos estratos y definir denominador para comparaciones relativas. | Acordar tamaño mínimo y cómo reportar selección por normalización disponible. |
| P6 | Separar las tres medidas y usar par de coordenadas solo cuando sea necesario para una ubicación. | Resolver catálogo y variantes con evidencia oficial antes de mapas; no equiparar etiqueta con geografía validada. |
| P8 | Separar año constructivo potencial de cobertura energética conjunta; tratar múltiples edificios como estrato, no exclusión automática. | Verificar renovaciones, perimetraje y significado de recuentos no positivos antes de crear cohortes. |
| P9 | Mantener GEI total para disponibilidad anual y distinguir universos de composición y seguimiento. | Aprobar año/cohorte y regla de permanencia antes de Pareto/ABC; verificar cambios de cobertura de emisiones por año. |

**Continuación propuesta:** revisar estas decisiones junto con P4, P7 y P10, sin convertir los recuentos en aprobación. Tras acuerdo explícito y autorización posterior, implementar solo indicadores de elegibilidad por pregunta en memoria, con claves, motivo, denominador, versión de regla y comprobación de no modificación de la base. P1/P5 pueden compartir conteos de estratos sin M2; P2 puede reportar aplicabilidad y faltantes; P3/P6/P8/P9 pueden usar máscaras de presencia y control técnico separadas. Quedan fuera las cinco métricas de Luis, la aplicación definitiva de limpieza y C3.
