# C2B-R1 · Propuesta de elegibilidad por pregunta

**Para revisión del Grupo 3.** Esta matriz propone qué filas, propiedades o pares podrían entrar en cada análisis. **No aprueba ni aplica reglas de limpieza.** Parte de C2A-R8, squash del PR #5 en `0434791468806e1812df38d75b2e14a75e6b56da`, sin depender del PR #4.

## Cómo leer la propuesta

- **Verificado en C2A:** **A** cuenta unidades con todos los campos del escenario observados; **B** cuenta, dentro de A, las que pasan los controles técnicos de ese escenario. Un cero observado puede contar en A; B no certifica confiabilidad ni equivale a elegibilidad.
- **Propuesto para C2B:** **C** es la elegibilidad para un análisis concreto. No se calculó ningún recuento C. Las condiciones de esta matriz son candidatas; pueden reducir una muestra analítica, pero no eliminan registros del conjunto original.
- **Acuerdos vigentes:** preservar el CSV y las claves, distinguir faltantes de ceros y tratar R1–R3 como diagnóstico. No hay nuevas reglas C aprobadas. La base conserva 28.329 filas, 30 columnas y 197.703 ausencias; las 6.634 marcas R1–R3 no son exclusiones globales.

Fuentes: [preguntas definitivas](preguntas_de_negocio.md), [cobertura verificada](matriz_cobertura_preguntas_C2.md), [plan de limpieza](plan_limpieza_C2.md), [contrato del CSV](contrato_datos.md), [diccionario de variables](diccionario_datos.md) y [Notebook 02](../notebooks/02_limpieza_transformacion.ipynb). Los recuentos se trasladan desde C2A, no se recalculan en esta fase.

**Campos abreviados:** año = `Data Year`; uso = `Primary Property Type`; superficie = `Gross Floor Area - Buildings (sq ft)`; GEI total = `Total GHG Emissions (Metric Tons CO2e)`; intensidad GEI = `GHG Intensity (kg CO2e/sq ft)`. Site EUI y su versión normalizada por clima están en kBtu/pie². Se conserva `Row_ID` para identificar la fila; los paneles se arman por `ID` y año, sin unir filas de distintos años solo por `ID`.

## Matriz: unidad, requisitos y evidencia A/B

La base es de **28.329 filas propiedad-año** de 2014–2023 salvo donde se especifica otro período o denominador. «A/B» muestra recuentos, no porcentajes ni muestras definitivas. Los campos de la columna son requisitos **candidatos** del escenario indicado, no filtros aprobados.

| Pregunta y objetivo | Unidad y período | Campos indispensables por escenario candidato | Evidencia A/B de C2A |
| --- | --- | --- | --- |
| **P1 · Detectar consumos atípicos entre pares** | Propiedad-año, 2014–2023 | ID, año, uso, superficie y Site EUI como medida inicial. | **22.692 / 22.692** para ese conjunto. |
| **P2 · Medir completitud y confiabilidad del reporte** | Propiedad-año y campo, 2014–2023 | Claves y `Reporting Status`; el campo evaluado puede faltar. Uso para estratificar, con grupo «sin dato». | Estado: **28.329 / 28.329**. Escenario con superficie, uso, Site EUI y GEI total: **21.710 / 21.710**. No es una prueba de confiabilidad. |
| **P3 · Contrastar ENERGY STAR con consumo y emisiones** | Propiedad-año, 2014–2023 | Año, `ENERGY STAR Score` y la medida correspondiente; Site EUI y GEI total juntos para un contraste conjunto. Uso y superficie para comparaciones estratificadas. | Score + Site EUI **19.637 / 19.637**; score + GEI total **18.595 / 18.595**; las tres juntas **18.595 / 18.595**. No se midió aquí el efecto de añadir estratos. |
| **P4 · Comparar la evolución anual con un panel común** | Propiedad-año para cortes; ID para panel fijo; ID × ventana para pares, 2014–2023 | ID, año y Site EUI; para panel o pares debe observarse en los años exigidos. Uso si se presenta por tipo. | Cortes: **22.870 / 22.870** filas. Panel de diez años: **140 / 140** de 3.852 ID, con 208 ID que tienen fila en los diez años. Pares: **18.134 / 18.134** ventanas observadas, no ID únicos. |
| **P5 · Medir el efecto de la normalización climática entre pares** | Propiedad-año, 2014–2023 | Año, uso, superficie, Site EUI y `Weather Normalized Site EUI (kBtu/sq ft)` de la misma fila. | Ambas EUI: **21.759 / 21.759**. Con uso y superficie: **21.581 / 21.581**; B verifica además uso conocido y las tres magnitudes positivas. |
| **P6 · Comparar intensidades entre áreas comunitarias** | Propiedad-año; agregación por área, año y estrato, 2014–2023 | `Community Area`, año, uso, superficie, Site EUI e intensidad GEI según el indicador; ubicación validada solo si el análisis es cartográfico. | Escenario de referencia con etiqueta, Site EUI y **GEI total**: **21.532 / 21.532**. No equivale a cobertura de intensidad GEI, geometría ni todos los estratos requeridos. |
| **P7 · Relacionar fuentes de energía con intensidad de GEI** | Propiedad-año por canasta de fuentes, 2014–2023 | Año, uso, intensidad GEI y consumos de la canasta elegida en kBtu. Electricidad y gas para el escenario de dos fuentes; otras fuentes se estudian por disponibilidad. | Electricidad + gas: **21.484 / 21.372**. Además de uso e intensidad GEI: **20.272 / 20.271**. Cinco fuentes simultáneas: **0 / 0**, con o sin GEI total. |
| **P8 · Comparar antigüedad y tamaño dentro de cada uso** | Propiedad-año, 2014–2023 | Año, `Year Built`, uso, superficie, Site EUI e intensidad GEI para el escenario conjunto. | Año de construcción solo: **23.297 / 23.297**. Escenario conjunto con intensidad GEI: **21.703 / 21.703**; con GEI **total** en vez de intensidad: **21.705 / 21.705**. |
| **P9 · Medir concentración, composición y permanencia** | Propiedad-año para concentración y composición; ID para permanencia, 2014–2023 | ID, año y GEI **total**; añadir uso o área para describir composición, y exigir GEI de las ventanas comparadas al estudiar permanencia. | GEI total: **21.714 / 21.714**; con uso y área: **21.533 / 21.533**. GEI en al menos dos años: **3.241 / 3.241** de 3.852 ID; no es permanencia en el grupo A. |
| **P10 · Distinguir cambios de estrellas y trayectorias** | ID emparejado en 2018 y 2023; ID con serie 2018–2023 para trayectoria | ID, año y `Chicago Energy Rating`. Usar `Reporting Status` y el indicador de exención para contextualizar; uso, superficie y `Year Built` para perfilar casos. | Extremos: **2.727 / 2.727** de 3.745 ID, incluido el cero municipal; **2.133** tienen 1–4 en ambos. Seis años: **2.521** ID con todos los valores y **1.398** con 1–4 en los seis, sobre 3.803 ID de esa ventana. Los recuentos 1–4 no son C ni prueban una trayectoria de mejora. |

## Candidatas C: reglas, comparabilidad y pendientes

### P1 · Atípicos entre pares

- **C candidata:** uso conocido, superficie positiva y medida de energía observada con unidad coherente. Un faltante en cualquiera impide la comparación, no la auditoría de la fila. Conservar los ceros informados y revisar su plausibilidad; no usar negativos dudosos para construir el grupo de referencia. Conservar los extremos válidos: son justamente candidatos a auditoría.
- **Comparabilidad y sesgo:** comparar año, uso y rango de tamaño; mostrar cuántos casos quedan fuera en tipos escasos, campus o reportes incompletos.
- **Aprobar / PR #4:** decidir Site EUI frente a consumo absoluto, estratos, mínimos, empates y método de detección. No adoptar ni reproducir el percentil M2 de Luis.

### P2 · Calidad del reporte

- **C candidata:** mantener todas las filas para medir completitud, incluidas las marcadas R1–R3. Distinguir campo vacío, no aplicable, año sin registro, cero reportado y valor negativo/extremo por revisar; estos últimos son señales para auditar, no faltantes.
- **Comparabilidad y sesgo:** presentar numerador y denominador por campo, año, estado y uso. No comparar directamente universos de años con diferente esquema o cobertura de reporte; excluir no reportantes sesgaría el diagnóstico.
- **Aprobar / PR #4:** decidir campos aplicables por año y qué evidencia permite llamar confiable a un reporte. No depende de métricas derivadas.

### P3 · ENERGY STAR, energía y emisiones

- **C candidata:** score entre 1 y 100 y medida del contraste observada y técnicamente válida; separar los pares del análisis que requiere las tres medidas. Score ausente o fuera de rango no se reemplaza. Conservar ceros de energía o GEI para revisión según la medida elegida; negativos requieren comprobación. Un valor extremo válido puede ser un caso discordante de interés.
- **Comparabilidad y sesgo:** separar puntuación, intensidad y totales; comparar año, uso y tamaño. Informar a quién deja fuera la falta de score, sin extrapolar esa muestra a todas las propiedades.
- **Aprobar / PR #4:** elegir medidas, estratos y umbrales de discordancia. ENERGY STAR original no se sustituye por el percentil local M2 ni por las estrellas municipales.

### P4 · Cortes, panel y pares

- **C candidata:** en cada corte exigir Site EUI observada y técnicamente consistente; en panel fijo conservar el mismo conjunto de ID con EUI en todos los años definidos; en pares exigir los dos años consecutivos observados sin saltar vacíos. Separar falta de fila de falta de EUI. Conservar ceros para revisión; si luego se calcula una tasa, el valor inicial debe ser positivo. Revisar un negativo o un salto extremo antes de atribuirlo a desempeño.
- **Comparabilidad y sesgo:** publicar las tres bases por separado. Los cortes cambian de composición; el panel fijo puede favorecer a quienes reportan de forma sostenida. Documentar cambios de uso, superficie y perímetro de campus.
- **Aprobar / PR #4:** acordar ventana, estabilidad y tratamiento de discontinuidades. M5 podría complementar los pares; el umbral de superficie de Luis no es requisito de los cortes ni del panel de C2B.

### P5 · Comparación pareada por clima

- **C candidata:** las dos EUI deben estar en la misma fila, con uso conocido y superficie positiva. Falta de una EUI impide el par. Conservar ceros observados; distinguir el escenario descriptivo del relativo, que necesita un denominador positivo. Negativos se revisan; los cambios extremos válidos se reportan como sensibilidad, no se recortan.
- **Comparabilidad y sesgo:** congelar los mismos registros para ambas medidas en cada estrato de año, uso y tamaño. Medir la pérdida de cobertura por faltantes de normalización, no comparar rankings de poblaciones distintas.
- **Aprobar / PR #4:** decidir si ambos valores deben ser positivos en cada escenario, mínimos de grupo, tratamiento de empates y medida del cambio. M2 no mide por sí solo el efecto climático; no se duplica aquí.

### P6 · Comparación territorial

- **C candidata:** usar etiqueta comunitaria verificada y métrica observada, con uso y superficie comparables. Una etiqueta faltante o dudosa no se asigna por proximidad; el mapa de puntos necesita coordenadas verificadas, pero un agregado por etiqueta puede no necesitarlas. Conservar ceros, revisar negativos y no borrar extremos válidos.
- **Comparabilidad y sesgo:** comparar por año, uso y tamaño; reportar tamaños de muestra y cobertura por área. Exigir geocodificación perfecta en todos los escenarios puede dejar fuera áreas de forma desigual.
- **Aprobar / PR #4:** acordar el cruce de etiquetas, el perímetro geográfico, la medida de GEI y los mínimos. Usar la intensidad GEI original por superficie; no sustituirla por M4, que es por energía.

### P7 · Canastas de combustibles

- **C candidata:** empezar por electricidad y gas observados, no negativos y con al menos uno positivo; añadir uso conocido e intensidad GEI observada y técnicamente válida al contrastar emisiones. Un cero registrado de una fuente puede conservarse si la otra es positiva. Dos ceros no permiten una proporción. Faltante no significa cero ni ausencia de uso; revisar negativos y extremos sin truncarlos.
- **Comparabilidad y sesgo:** fijar el mismo denominador, año y uso para cada comparación. Analizar otras fuentes por separado donde se observaron. No exigir las cinco conjuntamente ni presentar la suma parcial como consumo total; exigir información de todas las fuentes dejaría la muestra vacía.
- **Aprobar / PR #4:** decidir canastas, tratamiento de otras fuentes y comparabilidad con la estimación de energía en sitio. M3 y M4 quedan separados; no se recalculan en esta fase.

### P8 · Antigüedad, tamaño y uso

- **C candidata:** distinguir edad potencialmente calculable (año constructivo coherente con el año de referencia) de un cruce energético con uso conocido, superficie positiva y las intensidades requeridas. Conservar faltantes y no derivar edad para un año incoherente. Cero de EUI o GEI se conserva en la base; para un logaritmo solo sirven positivos. Revisar negativos y edades o intensidades extremas sin excluirlas automáticamente.
- **Comparabilidad y sesgo:** estratificar por uso, tamaño y año; separar o documentar campus y renovaciones porque `Year Built` puede referirse a una renovación integral. Exigir todos los campos reduce cobertura de construcciones con historial incompleto.
- **Aprobar / PR #4:** decidir límites constructivos, cohortes y cortes de tamaño. El año de construcción original sirve para diagnosticar; no se duplican edad ni cohortes M1.

### P9 · Concentración, composición y permanencia

- **C candidata:** para concentración, usar GEI total observado y técnicamente válido por año; conservar los ceros informados y exigir total anual positivo si se expresa una proporción. Negativos requieren verificación y los extremos válidos deben conservarse, pues pueden explicar concentración. Para composición, indicar cobertura de uso y área sin cambiar silenciosamente el denominador de emisiones; para permanencia, ausencia de GEI significa estado indeterminado, no que la propiedad salió del grupo.
- **Comparabilidad y sesgo:** mostrar cobertura y denominador de emisiones por año; el universo de concentración no es el de composición ni el longitudinal. La falta de reporte anual puede cambiar la concentración aparente.
- **Aprobar / PR #4:** definir método ABC anual, empates, cortes y permanencia; no se aplica ABC ni se confunde con A/B/C de cobertura. M4 puede contextualizar intensidad, no reemplaza el GEI total ni es requisito de P9.

### P10 · Reporte, transiciones y trayectorias

- **C candidata:** para comparar desempeño entre extremos exigir calificaciones 1–4 observadas en ambos años. El **cero municipal indica falta de reporte o de información obligatoria, no la peor calificación**; conservarlo aparte de un faltante, de una fila ausente y de una exención. Negativos o valores fuera del rango se revisan. Entre calificaciones válidas, un cambio grande amerita comprobar contexto, no borrarlo.
- **Comparabilidad y sesgo:** separar la transición 2018 ↔ 2023 de una trayectoria con evidencia en años intermedios. Informar el denominador y la pérdida de cobertura de cada ventana; exigir continuidad puede favorecer a reportantes persistentes. No usar ENERGY STAR como sustituto de las estrellas.
- **Aprobar / PR #4:** acordar tratamiento de exenciones, comparabilidad entre años y definición de mejora sostenida. M1 y M5 podrían caracterizar casos después; ninguna es necesaria para construir la elegibilidad de estrellas.

## Decisiones del equipo y siguiente paso

Antes de aplicar reglas, el Grupo 3 debe acordar: **(1)** medidas y estratos comparables de P1/P3/P5/P6/P8; **(2)** cómo tratar aplicabilidad, estados y paneles en P2/P4; **(3)** canasta y denominador de P7; **(4)** universo anual, cortes y permanencia de P9; y **(5)** exenciones, comparabilidad y continuidad de P10. Los parámetros del PR #4 se revisan por separado. Esta propuesta no modifica la [bitácora metodológica](decisiones_metodologicas.md).

**C2B-R2 recomendado:** revisar primero las propuestas de P4, P7 y P10, porque cambian la unidad, el denominador o el significado del cero. Una vez aprobadas y con autorización separada, probar en memoria indicadores de elegibilidad por escenario, sin borrar filas: registrar regla, motivo, base, A/B/C, solapamientos y cobertura por año, uso y estado; para paneles, además, contar propiedades o pares según corresponda. Comparar con C2A y conservar los identificadores. No generar un CSV procesado ni incorporar las métricas de Luis en ese piloto.
