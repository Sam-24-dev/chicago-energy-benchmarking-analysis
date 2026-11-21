# Nuevas métricas (features)

Cinco métricas que no existen en el dataset original, acordadas por el Grupo 3 el 2026-11-20. Se calculan en [`notebooks/02b_metricas.ipynb`](../notebooks/02b_metricas.ipynb) sobre el CSV original y antes de la limpieza. Cada métrica aplica solo los filtros que necesita y queda vacía (`NaN`) cuando no se puede calcular. Las cifras de cobertura usan como denominador los 28.329 registros originales y deberán recalcularse sobre los datos limpios.

| # | Métrica | Columna | Unidad | Preguntas | Registros válidos |
| --- | --- | --- | --- | --- | ---: |
| 1 | Edad del edificio y cohorte constructiva | `edad_edificio`, `cohorte_constructiva` | años | 8, 10 | 22.686 (80,08 %) |
| 2 | Percentil de Site EUI entre pares | `percentil_eui_pares` | 0–100 | 1, 5 | 19.134 (67,54 %) |
| 3 | Proporción eléctrica | `prop_electrica` | 0–1 | 7 | 21.372 (75,44 %) |
| 4 | Intensidad de carbono de la energía | `intensidad_carbono` | kg CO₂e/kBtu | 7, 9 | 21.710 (76,64 %) |
| 5 | Cambio interanual de Site EUI | `cambio_eui_pct` | % | 4, 10 | 15.856 (55,97 %) |

## 1. Edad del edificio y cohorte constructiva

- **Fórmula:** `edad_edificio = Data Year − Year Built`.
- **Cohortes:** antes de 1920, 1920–1945, 1946–1979, 1980–1999 y 2000 o después, agrupadas a partir de las categorías de año de construcción de CBECS.
- **Filtros:** `Year Built` entre 1800 y el año de reporte; `Site EUI > 0`.
- **Para qué sirve:** comparar el desempeño energético entre épocas constructivas dentro de cada tipo de uso.
- **Limitación:** según la ficha oficial, `Year Built` puede corresponder a una renovación integral.
- **Referencia:** U.S. Energy Information Administration (2022).

## 2. Percentil de Site EUI entre pares

- **Fórmula:** percentil (0–100) de la Site EUI dentro de su grupo de pares. Un valor alto significa más consumo por pie² que los pares, al contrario del ENERGY STAR Score.
- **Grupo de pares:** mismo `Primary Property Type`, mismo rango de superficie y mismo `Data Year`.
- **Rangos de superficie:** < 50k, 50k–100k, 100k–200k, 200k–500k y > 500k pies², basados en las categorías de tamaño de CBECS.
- **Filtros:** tipo conocido y distinto de `Not Available`; superficie y Site EUI > 0; grupo con al menos 20 registros (159 grupos). Quedan fuera 3.558 registros de grupos pequeños.
- **Para qué sirve:** detectar edificios atípicos frente a sus pares y comparar la priorización antes y después de normalizar por clima.
- **Referencias:** U.S. Environmental Protection Agency (2021a), porque el ENERGY STAR Score es un percentil frente a edificios del mismo uso; Kontokosta y Tull (2017), porque el tamaño influye en la energía por pie².

## 3. Proporción eléctrica

- **Fórmula:** `prop_electrica = Electricidad / (Electricidad + Gas natural)`.
- **Alcance:** representa solo electricidad y gas, las dos fuentes principales. El dataset no tiene una columna de consumo total. En el 86,2 % de los registros, electricidad y gas cubren al menos el 90 % de la energía total reportada (`Site EUI × superficie`).
- **Filtros:** electricidad y gas informados, no negativos y con suma > 0.
- **Marca auxiliar:** `usa_otras_fuentes` es verdadero en los 793 registros que además reportan vapor distrital, agua helada distrital u otros combustibles mayores que 0. Conviene analizarlos por separado.
- **Para qué sirve:** relacionar la mezcla de fuentes con la intensidad de emisiones.
- **Referencia:** U.S. Energy Information Administration (2022).

## 4. Intensidad de carbono de la energía

- **Fórmula:** `intensidad_carbono = (Total GHG Emissions × 1000) / (Site EUI × Gross Floor Area)`. Se multiplica por 1000 para pasar de toneladas a kg; el denominador es la energía total consumida en sitio, en kBtu.
- **Diferencia con `GHG Intensity (kg CO2e/sq ft)`:** esa columna mide emisiones por pie², es decir, cuánto emite el edificio para su tamaño. La nueva métrica mide emisiones por unidad de energía, es decir, qué tan intensiva en carbono es la energía según su mezcla de fuentes.
- **Filtros:** emisiones, Site EUI y superficie > 0.
- **Control de consistencia:** `GHG Intensity / Site EUI` también da kg CO₂e/kBtu. La diferencia relativa mediana entre ambos cálculos es 0,36 %. La marca `alerta_carbono_inconsistente` señala los 2.393 registros con una diferencia mayor al 10 %, como insumo para la limpieza.
- **Referencia:** U.S. Environmental Protection Agency (2021b).

## 5. Cambio interanual de Site EUI

- **Fórmula:** `cambio_eui_pct = (EUI año t − EUI año t−1) / EUI año t−1 × 100`, por `ID`. Se asigna al registro del año t.
- **Filtros:** misma propiedad en años consecutivos; Site EUI > 0 en ambos años; superficie con un cambio de 10 % o menos entre ambos años, para no confundir una ampliación o corrección del área con un cambio de consumo.
- **Cobertura:** 15.856 pares de 3.163 propiedades. La mediana es −0,4 %, pero hay valores extremos (el máximo supera el 12.000 %). En el análisis conviene usar medianas e IQR y revisar esos casos en la limpieza.
- **Para qué sirve:** seguir la evolución de las mismas propiedades y clasificar trayectorias de mejora o deterioro.
- **Referencia:** City of Chicago (2022). Los informes anuales comparan el consumo de los mismos edificios en años consecutivos.

## Referencias

- City of Chicago. (2022). *2021 Chicago Energy Benchmarking Report*. Chicago Department of Environment. https://www.chicago.gov/city/en/depts/mayor/supp_info/chicago-energy-benchmarking/Chicago_Energy_Benchmarking_Reports_Data.html
- Kontokosta, C. E., & Tull, C. (2017). A data-driven predictive model of city-scale energy use in buildings. *Applied Energy, 197*, 303–317. https://doi.org/10.1016/j.apenergy.2017.04.005
- U.S. Energy Information Administration. (2022). *2018 Commercial Buildings Energy Consumption Survey (CBECS)*. https://www.eia.gov/consumption/commercial/data/2018/
- U.S. Environmental Protection Agency. (2021a). *Portfolio Manager Technical Reference: ENERGY STAR Score*. ENERGY STAR. https://www.energystar.gov/buildings/tools-and-resources/portfolio-manager-technical-reference-energy-star-score
- U.S. Environmental Protection Agency. (2021b). *Portfolio Manager Technical Reference: Greenhouse Gas Emissions*. ENERGY STAR. https://portfoliomanager.energystar.gov/pdf/reference/Emissions.pdf

Los años de publicación del informe de Chicago y de las tablas CBECS deben confirmarse en la portada de cada documento antes de la entrega.
