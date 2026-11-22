# Nuevas métricas (features)

Cinco métricas que no existen en el dataset original, definidas por el Grupo 3 el 2026-11-20. Se calculan en [`notebooks/02b_metricas.ipynb`](../notebooks/02b_metricas.ipynb) a partir del CSV original mediante una copia numérica de trabajo. Cada métrica aplica solo los filtros que necesita y queda vacía (`NaN`) cuando no se puede calcular. Las cifras de cobertura usan como denominador los 28.329 registros originales y no implican que se hayan recalculado sobre el SQLite procesado.

**Parámetros acordados por el grupo el 2026-11-21:** el mínimo de 20 registros por grupo de pares (M2) y la tolerancia de hasta 10 % inclusive en el cambio de superficie (M5). El acuerdo está registrado en la [bitácora metodológica](decisiones_metodologicas.md).

| # | Métrica | Columna | Unidad | Preguntas | Registros válidos |
| --- | --- | --- | --- | --- | ---: |
| 1 | Edad del edificio y cohorte constructiva | `edad_edificio`, `cohorte_constructiva` | años | 8, 10 | 23.296 (82,23 %) |
| 2 | Percentil de Site EUI entre pares | `percentil_eui_pares` | 0–100 | 1, 5 | 19.134 (67,54 %) |
| 3 | Proporción eléctrica | `prop_electrica` | 0–1 | 7 | 21.372 (75,44 %) |
| 4 | Intensidad de carbono de la energía | `intensidad_carbono` | kg CO₂e/kBtu | 7, 9 | 21.710 (76,64 %) |
| 5 | Cambio interanual de Site EUI | `cambio_eui_pct` | % | 4, 10 | 15.856 (55,97 %) |

En cada ficha se distingue lo que procede de la fuente citada de lo que es una **adaptación del equipo**.

## M1. Edad del edificio y cohorte constructiva

- **Fórmula:** `edad_edificio = Data Year − Year Built`.
- **Filtro:** `1800 ≤ Year Built ≤ Data Year`. La edad no depende de los datos de energía.
- **Cobertura:**
  - 23.296 registros tienen año de construcción válido y edad calculada.
  - 22.686 de ellos además tienen `Site EUI > 0`. Estos son los que se pueden relacionar con el consumo en la pregunta 8.
  - El diagnóstico C2B-P8.1 cuenta 23.297 porque usa `0 < Year Built ≤ Data Year`. La diferencia es un registro anterior a 1800.
- **De la fuente:** las nueve categorías de año de construcción de la Tabla C1 de CBECS 2018: antes de 1920, 1920–1945, 1946–1959, 1960–1969, 1970–1979, 1980–1989, 1990–1999, 2000–2009 y 2010–2018.
- **Adaptación del equipo:** se agrupan en cinco cohortes (antes de 1920, 1920–1945, 1946–1979, 1980–1999 y 2000 o después) para tener grupos de tamaño suficiente.
- **Limitación:** según la ficha oficial, `Year Built` puede corresponder a una renovación integral.
- **Referencia:** U.S. Energy Information Administration (2022).

## M2. Percentil de Site EUI entre pares

- **Fórmula:** percentil empírico (0–100) de la Site EUI dentro de su grupo de pares. Un valor alto significa más consumo por pie² que los pares.
- **No equivale al ENERGY STAR Score.** El puntaje de la EPA también es un percentil frente a edificios del mismo uso, pero se basa en EUI de fuente, en una regresión que ajusta por clima y operación, y en una distribución nacional. Esta métrica solo ordena la Site EUI observada dentro del dataset.
- **Grupo de pares:** mismo `Primary Property Type`, mismo rango de superficie y mismo `Data Year`.
- **Rangos de superficie** (pies², intervalos cerrados por la derecha):

  | Rango | Intervalo |
  | --- | --- |
  | ≤ 50.000 | (0; 50.000] |
  | 50.001–100.000 | (50.000; 100.000] |
  | 100.001–200.000 | (100.000; 200.000] |
  | 200.001–500.000 | (200.000; 500.000] |
  | > 500.000 | (500.000; ∞) |

  Hay 108 candidatos con exactamente 50.000 pies², que quedan en "≤ 50.000"; 36 con 100.000 y 15 con 200.000 quedan en el rango inferior correspondiente.
- **De la fuente:** los cortes de 50.000, 100.000, 200.000 y 500.000 pies² siguen las categorías de superficie de la Tabla C1 de CBECS 2018 (por ejemplo, "50,001 to 100,000").
- **Adaptación del equipo:** las categorías de CBECS menores a 50.000 pies² se agrupan en una sola, porque el programa de Chicago cubre en general edificios de más de 50.000 pies².
- **Filtros:** tipo conocido y distinto de `Not Available`; superficie y Site EUI > 0.
- **Parámetro acordado (2026-11-21):** solo se calcula en grupos con al menos 20 registros. Con ese mínimo quedan 19.134 registros en 159 grupos; 3.558 candidatos quedan sin percentil.
- **Para qué sirve:** detectar edificios atípicos frente a sus pares y comparar la priorización antes y después de normalizar por clima.
- **Referencias:**
  - U.S. Environmental Protection Agency (2021): comparación por percentil frente a pares del mismo uso.
  - Kontokosta y Tull (2017): el tamaño influye en la energía por pie², por eso se compara dentro del mismo rango.

## M3. Proporción eléctrica

- **Fórmula:** `prop_electrica = Electricidad / (Electricidad + Gas natural)`.
- **Alcance:** representa solo electricidad y gas, que son las dos fuentes principales según la Tabla C1 de CBECS 2018. El dataset no tiene una columna de consumo total.
- **Filtros:** electricidad y gas informados, no negativos y con suma > 0 (21.372 registros).
- **Marca auxiliar:** `usa_otras_fuentes` es verdadero en los 793 registros que además reportan vapor distrital, agua helada distrital u otros combustibles mayores que 0. Conviene analizarlos por separado.
- **Contraste descriptivo:** electricidad + gas se compara con una estimación de la energía total, `Site EUI × superficie`.
  - Hay 21.180 registros evaluables, es decir, con esa estimación positiva.
  - En 18.251 de ellos (86,2 %) la suma alcanza al menos el 90 % de la estimación.
  - En 8.637 la suma supera la estimación, lo que puede deberse a redondeos, al cálculo de la EUI o a la superficie reportada.
  - Este contraste no demuestra cobertura del consumo total ni ausencia de otras fuentes.
- **Para qué sirve:** relacionar la mezcla de fuentes con la intensidad de emisiones.
- **Referencia:** U.S. Energy Information Administration (2022).

## M4. Intensidad de carbono de la energía

- **Fórmula:** `intensidad_carbono = (Total GHG Emissions × 1000) / (Site EUI × Gross Floor Area)`.
  - Se multiplica por 1000 para pasar de toneladas a kg.
  - El denominador es la energía total consumida en sitio, en kBtu.
- **De la fuente:** la EPA calcula las emisiones "multiplying the site energy for each fuel by the emissions factor for that specific fuel type". Por eso, emisiones / energía en sitio resume el factor de emisión promedio de la mezcla de fuentes del edificio.
- **Diferencia con `GHG Intensity (kg CO2e/sq ft)`:** esa columna mide emisiones por pie², es decir, cuánto emite el edificio para su tamaño. La nueva métrica mide emisiones por unidad de energía.
- **Filtros:** emisiones, Site EUI y superficie > 0 (21.710 registros).
- **Alerta `alerta_ghg_inconsistente`:**
  - Compara `Total GHG Emissions × 1000` con `GHG Intensity × superficie`, que deberían dar los mismos kg CO₂e.
  - De 21.708 registros comparables, la diferencia relativa mediana es 0,36 %, y 2.393 superan el 10 %.
  - Son alertas para investigar la coherencia entre emisiones totales, intensidad de emisiones y superficie, no errores confirmados.
  - El contraste no valida la EUI: al comparar la métrica con `GHG Intensity / Site EUI`, la EUI se cancela algebraicamente.
- **Referencia:** U.S. Environmental Protection Agency (2025).

## M5. Cambio interanual de Site EUI

- **Fórmula:** `cambio_eui_pct = (EUI año t − EUI año t−1) / EUI año t−1 × 100`, por `ID`. Se asigna al registro del año t.
- **Filtros, en orden:**

  | Paso | Condición | Pares |
  | --- | --- | ---: |
  | 1 | Misma propiedad en años consecutivos, con Site EUI > 0 en ambos | 18.134 |
  | 2 | Además, superficie > 0 en ambos años | 17.794 |
  | 3 | Además, cambio de superficie de hasta 10 % inclusive, en aumento o disminución (**parámetro acordado el 2026-11-21**) | 15.856 |

  El resultado final cubre 3.163 propiedades.
- **De la fuente:** el informe de Chicago de 2021 compara las mismas propiedades en años consecutivos de reporte: "Approximately 2,300 properties that benchmarked and reported in 2019 and again benchmarked and reported in 2021 (three consecutive reporting years) [...] saw a reduction in energy use per sq. ft. by 6.5%" (City of Chicago, s. f., p. 11). El informe aclara que esa comparación toma en cuenta "changes in the property size".
- **Adaptación del equipo:** el límite concreto de 10 % de cambio de superficie busca no confundir una ampliación o corrección del área con un cambio de consumo. No proviene de la fuente citada.
- **Precisión decimal:** en punto flotante, `110 / 100 − 1` da `0.10000000000000009`, así que una comparación directa rechazaría un aumento exacto de 10 %. Redondear tampoco sirve: con 9 decimales se aceptaría un cambio de 10,00000004 %. Por eso la regla se evalúa en aritmética decimal exacta (`Decimal`): se acepta el par si `|superficie actual − superficie previa| ≤ 0,10 × superficie previa`.
- **Pruebas en el notebook:** se aceptan el aumento y la disminución exactos de 10 %, incluido un caso con decimales reales (400.491,8 → 440.540,98). Se rechazan los cambios apenas superiores: 110,0001, 89,9999, 110,00000004 y 89,99999996 sobre 100. En los datos reales el resultado no cambia (15.856 pares).
- **Distribución:** la mediana es −0,4 %, pero hay valores extremos (el máximo supera el 12.000 %). En el análisis conviene usar medianas e IQR y revisar esos casos en la limpieza.
- **Para qué sirve:** seguir la evolución de las mismas propiedades y clasificar trayectorias de mejora o deterioro.
- **Referencia:** City of Chicago (s. f.).

## Referencias

- City of Chicago. (s. f.). *2021 Chicago Energy Benchmarking Report*. https://chicago.gov/content/dam/city/progs/env/Energy-Benchmark-Reports/2021%20Chicago%20Energy%20Benchmarking%20Report.pdf
- Kontokosta, C. E., & Tull, C. (2017). A data-driven predictive model of city-scale energy use in buildings. *Applied Energy, 197*, 303–317. https://doi.org/10.1016/j.apenergy.2017.04.005
- U.S. Energy Information Administration. (2022). *2018 Commercial Buildings Energy Consumption Survey: Table C1. Total energy consumption by major fuel, 2018* (revisada en diciembre de 2022). https://www.eia.gov/consumption/commercial/data/2018/ce/pdf/c1.pdf
- U.S. Environmental Protection Agency. (2021). *Portfolio Manager Technical Reference: ENERGY STAR Score* (abril de 2021). ENERGY STAR. https://portfoliomanager.energystar.gov/pdf/reference/ENERGY%20STAR%20Score.pdf
- U.S. Environmental Protection Agency. (2025). *Portfolio Manager Technical Reference: Greenhouse Gas Emissions* (agosto de 2025). ENERGY STAR. https://portfoliomanager.energystar.gov/pdf/reference/Emissions.pdf

**Nota sobre el informe de Chicago:** el documento no indica fecha de publicación, por eso se cita como "s. f." según APA. "2021" es el año de reporte de los datos, no el de publicación; el texto menciona una convocatoria abierta hasta el 18 de agosto de 2023, lo que sugiere que se publicó en 2023.
