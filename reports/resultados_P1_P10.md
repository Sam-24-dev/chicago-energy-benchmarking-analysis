# Resultados P1–P10

Resultados descriptivos generados desde C2C.

## P1 — Intensidad atípica

Base 28,329; candidatos 22,692; grupos ≥20: 19,134; alertas altas IQR: 536. Sensibilidad ≥10/20/30: 20,488/19,134/18,279.

Figura: [figures/p1.png](figures/p1.png)

Limitación: Umbral 20 operativo, no universal; tamaño y uso no controlan ocupación ni operación.

## P2 — Completitud

Universo 28,329 filas; 197,703 valores ausentes de 849,870; mayor ausencia: All Other Fuel Use (kBtu) (99.7%).

Figura: [figures/p2.png](figures/p2.png)

Limitación: Agregados mezclan campos con distinta aplicabilidad; agua, estrellas y exención antes de 2018 son estructurales.

## P3 — ENERGY STAR

Muestra conjunta 18,595/28,329; Spearman score–EUI -0.676; score–GEI total -0.271; score–intensidad GEI -0.675. Medianas: score 62, EUI 76.5.

Figura: [figures/p3.png](figures/p3.png)

Limitación: Emisiones totales dependen también de superficie; correlaciones no son causales; gráfico recortado al percentil 99.

## P4 — Evolución

Cortes: 22,870 filas; panel: 140 propiedades. Mediana anual inicial/final: 88.0/72.3.

Figura: [figures/p4.png](figures/p4.png)

Limitación: El panel fijo es selectivo; cambios entre cortes no representan cambios individuales.

## P5 — Normalización

Misma población 21,581 propiedad-año; mediana diferencia 2.90 kBtu/pie²; mediana cambio relativo 3.90%; mediana |cambio de rango| 0.007.

Figura: [figures/p5.png](figures/p5.png)

Limitación: Diferencia de indicadores no identifica efecto causal del clima; rangos en grupos pequeños son inestables.

## P6 — Áreas declaradas

Muestra conjunta 21,530/28,329 filas; 6,029 grupos área-año-uso-tamaño; 15 grupos de mayor cobertura mostrados para 2023.

Figura: [figures/p6.png](figures/p6.png)

Limitación: No se valida ubicación; anomalía de coordenadas 2023 documentada históricamente. Tamaños y selección condicionan comparación.

## P7 — Fuentes

Muestra con uso e intensidad GEI 20,271/28,329; mediana fracción eléctrica 0.366. Cobertura adicional de otras fuentes: District Steam Use (kBtu): 5,258, District Chilled Water Use (kBtu): 5,475, All Other Fuel Use (kBtu): 60.

Figura: [figures/p7.png](figures/p7.png)

Limitación: La canasta omite otras fuentes; ausencia no es cero y la relación no es causal.

## P8 — Año constructivo y tamaño

Muestra 21,703/28,329; mediana edad aparente 49 años; Spearman edad–EUI 0.009. Estratos descriptivos, conteos abajo.

Figura: [figures/p8.png](figures/p8.png)

Limitación: Year Built puede indicar renovación; cohortes son operativas y el heatmap agrupa usos diferentes.

## P8 (ampliación) — Antigüedad y tamaño dentro de cada uso

6 usos con más edificios (Multifamily Housing, K-12 School, Office, College/University, Hotel, Senior Care Community); 2,977 ID. Spearman por uso con un dato por ID, en los usos con ≥ 100 ID: edad–EUI entre 0.00 y 0.18; edad–intensidad GEI entre -0.32 y 0.09; log área–EUI entre -0.14 y 0.07. Kruskal-Wallis en esos usos: ε² por cohorte entre 0.000 y 0.063, por tamaño entre 0.000 y 0.033. Uso pequeño aparte: Senior Care Community (n=73 ID): rho edad–EUI 0.66, edad–GEI 0.63. 10/36 pruebas significativas tras Bonferroni. Estratos uso×cohorte×tamaño: 77; evaluables 54; con peor desempeño en EUI e intensidad GEI a la vez: 7 (mayor razón EUI: Senior Care Community, 1951–1980, 50–100k, 1.71×). Sensibilidad sin filas multi-edificio: coinciden 7/7.

Figura: [figures/p8_boxplots_cohorte.png](figures/p8_boxplots_cohorte.png)
Figura: [figures/p8_heatmaps_uso.png](figures/p8_heatmaps_uso.png)
Figura: [figures/p8_peores_combinaciones.png](figures/p8_peores_combinaciones.png)

Limitación: Year Built puede indicar renovación; cohortes y tamaños son cortes operativos; la razón 1,10 es un umbral descriptivo, no un estándar; las correlaciones son débiles y no causales; usos y estratos pequeños quedan fuera del ranking.

## P9 — Concentración de GEI

21,714 propiedad-año con GEI no negativo; año final 2023: 990/2,572 edificios en A (38.5%). Ventanas A con siguiente año observado: 5,946; persisten en A: 5,652; tres principales áreas declaradas agrupadas: {'NEAR NORTH SIDE': 2000, 'LOOP': 1892, 'NEAR WEST SIDE': 764}.

Figura: [figures/p9.png](figures/p9.png)

Limitación: El edificio que cruza 80% se incluye en A; sin GEI siguiente no se cuenta como salida. áreas agrupadas por mayúsculas y espacios sin validar ubicación; sin mapas territoriales.

## Validación de consistencia

- Community Area: 157 etiquetas literales frente a 80 al unificar mayúsculas y espacios; 5,238 filas (18.7 %) tienen capitalización distinta a MAYÚSCULAS.
- P6: 6,513 grupos área-año-uso-tamaño con etiqueta literal frente a 6,029 al unificar capitalización.
- P9: grupo A por área, top 3 con etiqueta literal: NEAR NORTH SIDE 1658, LOOP 1646, NEAR WEST SIDE 606; con capitalización unificada: NEAR NORTH SIDE 2000, LOOP 1892, NEAR WEST SIDE 764.
- Cobertura anual de Site EUI positiva: 2014: 243, 2015: 1,521, 2016: 2,688, 2017: 2,761, 2018: 2,783, 2019: 2,243, 2020: 2,910, 2021: 2,576, 2022: 2,562, 2023: 2,583. 2019 conserva solo 81 % de las filas con EUI de 2018.
- Cobertura anual de GEI total observado: 2014: 240, 2015: 1,511, 2016: 2,673, 2017: 2,745, 2018: 2,769, 2019: 1,199, 2020: 2,896, 2021: 2,559, 2022: 2,550, 2023: 2,572. En 2019 solo 43 % de las filas con GEI de 2018: afecta P7, P8 (exige intensidad GEI) y P9 (el año 2019 no es comparable).
- EUI extrema en la base de P8: máximo 15,634 kBtu/pie²; 38 filas con EUI > 1.000. Medianas y Spearman son robustos a estos valores; promedios no lo son.
- P8: 1,956 de 21,703 filas (9.0 %) informan más de un edificio (la superficie es la suma de todos) y 33 no informan el número de edificios.

## P10 — Estrellas

Extremos comparables 2,133 ID; seis años válidos 1,398; mejora sostenida operativa 120. Ceros observados 2018–2023: 4,159.

Figura: [figures/p10.png](figures/p10.png)

Limitación: Exenciones ausentes son desconocidas; secuencia observada no demuestra causalidad ni continuidad fuera de los seis años.

## P10 (ampliación) — Trayectorias y perfil de la mejora

Entre 1,398 ID con seis años válidos: mejora sostenida 120, deterioro sostenido 120, estable 241, mixta 917. Entre extremos (2,133 ID): mejoran 741, igual 765, empeoran 627; ningún ID de 4 estrellas puede mejorar. Perfil de la mejora sostenida (n=120) frente a ID con ≤ 3,5 estrellas iniciales (n=816): edad mediana 48 vs 51 años (Mann-Whitney p=0.79), superficie mediana 151,415 vs 155,601 sq ft (p=0.34), distribución por uso p=0.51; estrellas iniciales medianas 2.0 vs 2.0 (p=0.860). Cambio mediano de Site EUI 2018→2023: mejora sostenida -25.1 % (n=120), deterioro sostenido 0.1 %, estable -13.1 %, mixta -14.0 %; mejora frente al contraste p=1.08e-21.

Figura: [figures/p10_clases.png](figures/p10_clases.png)
Figura: [figures/p10_perfiles.png](figures/p10_perfiles.png)
Figura: [figures/p10_lineas_eui.png](figures/p10_lineas_eui.png)

Limitación: Grupos pequeños (120 ID) y 2019 con poca EUI disponible; el techo de 4 estrellas y el piso de 1 condicionan quién puede mejorar o empeorar; la asociación con EUI no prueba que la mejora de estrellas se deba a mejoras energéticas; no se verificaron cambios de propietario, renovaciones ni reglas de cálculo de la calificación.
