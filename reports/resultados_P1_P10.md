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

Muestra conjunta 21,530/28,329 filas; 6,513 grupos área-año-uso-tamaño; 15 grupos de mayor cobertura mostrados para 2023.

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

## P9 — Concentración de GEI

21,714 propiedad-año con GEI no negativo; año final 2023: 990/2,572 edificios en A (38.5%). Ventanas A con siguiente año observado: 5,946; persisten en A: 5,652.

Figura: [figures/p9.png](figures/p9.png)

Limitación: El edificio que cruza 80% se incluye en A; sin GEI siguiente no se cuenta como salida. Sin mapas territoriales.

## P10 — Estrellas

Extremos comparables 2,133 ID; seis años válidos 1,398; mejora sostenida operativa 120. Ceros observados 2018–2023: 4,159.

Figura: [figures/p10.png](figures/p10.png)

Limitación: Exenciones ausentes son desconocidas; secuencia observada no demuestra causalidad ni continuidad fuera de los seis años.
