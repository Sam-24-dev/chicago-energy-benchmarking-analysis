# C2B-R3 · Decisiones pendientes de elegibilidad

**Estado: propuestas revisadas, pendientes de aprobación explícita.** Este documento consolida la [propuesta R1](matriz_elegibilidad_C2B_propuesta.md), el [piloto R2 con la corrección R2A](piloto_elegibilidad_C2B_R2.md) y el [piloto R2B](piloto_elegibilidad_C2B_R2B.md), a partir de las [diez preguntas definitivas](preguntas_de_negocio.md). No autoriza filtros, descartes ni imputaciones.

## Base y alcance de la revisión

- Base C2A-R8 integrada en `0434791468806e1812df38d75b2e14a75e6b56da`. Las huellas de los tres informes, el CSV, C1 y el Notebook 02 coinciden con sus checkpoints. El trabajo fue un **piloto de elegibilidad a partir del Notebook 02**; el notebook no se modificó.
- Se contrastaron los documentos de P1–P10, los **36 escenarios** de R2B y sus **18 referencias A/B** con la [matriz de cobertura C2A](matriz_cobertura_preguntas_C2.md). Se comprobaron 136 subtotales de los desgloses R2B y las sumas temporales y de motivos exclusivos de R2. Los motivos brutos pueden solaparse; se suman solo los exclusivos. La corrección P7 de R2A coincide con sus denominadores.
- **A** mide disponibilidad estructural, **B** aplica controles técnicos y **C** simula elegibilidad para una pregunta. El universo original sigue siendo el verificado en los pilotos: **28.329 filas × 30 columnas**, con **197.703 ausencias** y claves únicas. Esta auditoría fue documental; no repitió la ejecución ni cambió cifras. R1–R3 siguen siendo marcas diagnósticas, no exclusiones globales.

## A · P4, P7 y P10: retroalimentación favorable recibida

Se recibió una **valoración favorable de las propuestas** que se detallan abajo. Se registra como retroalimentación para el Grupo 3, sin atribuirla a una persona concreta. **No equivale a aprobación formal, unanimidad ni autorización para aplicar filtros.**

### P4 · Evolución energética

- **Objetivo:** describir cómo cambia Site EUI entre años y distinguir cambios de composición de comparaciones de la misma propiedad.
- **Propuesta y retroalimentación:** separar los cortes anuales de los pares consecutivos del mismo `ID`, exigir Site EUI válida en ambos años de cada par y presentar el panel fijo de diez años como análisis adicional.
- **Evidencia y alternativas:** con Site EUI `>0`, el piloto obtuvo **22.870/28.329 filas** en cortes, **18.134/28.686 pares ID × ventana** y **140/3.852 propiedades** en el panel 2014–2023. Probar `>0,5 kBtu/pie²` dio **22.865 filas, 18.129 pares y las mismas 140 propiedades** en el panel. La retroalimentación propone conservar `>0,5` únicamente como sensibilidad. No se usó el límite de variación de superficie del PR #4.
- **Justificación, riesgo y pendiente:** el par controla la identidad de la propiedad, no cambios de tamaño, uso o perímetro. Los cortes pueden cambiar de composición y el panel fijo favorece a reportantes persistentes. Confirmar qué se entiende por Site EUI válida en cada vista, las ventanas a publicar y cómo reportar sesgos.
- **Estado:** propuesta revisada, pendiente de aprobación explícita.

### P7 · Combustibles y emisiones

- **Objetivo:** estudiar disponibilidad y composición de fuentes energéticas en relación con la intensidad GEI original, con unidades y denominadores explícitos.
- **Propuesta y retroalimentación:** usar electricidad y gas **observados, no negativos y con al menos uno positivo**. Conservar un cero informado si la otra fuente es positiva; no imputar faltantes. Analizar otras fuentes por separado y no llamar «consumo energético total» a la suma de esas dos.
- **Evidencia y alternativas:** de **28.329 filas**, **21.484** tienen ambas fuentes observadas y **21.372** pasan la condición técnica. Al añadir uso conocido e intensidad GEI observada no negativa, quedan **20.271** (A estructural: **20.272**). La canasta de cinco fuentes simultáneamente observadas tiene **0** filas. R2A reconcilió **6.957** no candidatos técnicos y **8.058** conjuntos: los **1.101** adicionales carecen de intensidad GEI; **176** también carecen de uso conocido y se atribuyen primero a ese motivo, y **925** se atribuyen al faltante de intensidad.
- **Justificación, riesgo y pendiente:** el denominador positivo permite estudiar esa canasta, no inferir el consumo de las fuentes no observadas. Exigir intensidad GEI cambia la cobertura por año y no debe aplicarse a comparaciones solo energéticas. Confirmar el alcance de la canasta, cuándo exigir contexto de uso e intensidad GEI y cómo presentar las fuentes adicionales. No recalcular M3/M4 del PR #4.
- **Estado:** propuesta revisada, pendiente de aprobación explícita.

### P10 · Calificaciones y trayectorias

- **Objetivo:** distinguir cambios de calificación entre 2018 y 2023 de trayectorias sostenidas con evidencia intermedia.
- **Propuesta y retroalimentación:** comparar calificaciones de desempeño **1–4 incluidas las fracciones válidas**. Cero municipal indica falta de reporte o información obligatoria; no es bajo desempeño. La exención faltante de 2023 queda **desconocida**, no `false` ni motivo automático de exclusión.
- **Evidencia y alternativas:** los extremos tienen **2.727/3.745 propiedades** con ambos valores, **594** con algún cero y **2.133** con desempeño en ambos. En seis años son **2.521/3.803** con todos los valores y **1.398** con desempeño 1–4 en los seis. Excluir solo exenciones explícitas `true` no cambió esos recuentos de desempeño; exigir `false` explícito en toda la ventana dejó **0** en ambos escenarios. En 2023, las **2.521** filas con desempeño tienen el indicador ausente.
- **Justificación, riesgo y pendiente:** la falta del indicador no certifica exención o no exención. Su procedencia en 2023 no está resuelta; un criterio estricto seleccionaría por documentación, no por desempeño. Confirmar el manejo de exenciones y de años intermedios, y qué evidencia define una mejora sostenida. No inferirla de un par de extremos.
- **Estado:** propuesta revisada, pendiente de aprobación explícita.

## B · Otras siete preguntas: decisiones a presentar

Los recuentos de esta tabla resumen R2B; no convierten las alternativas C en reglas. Salvo indicación, la unidad es fila propiedad-año.

| Pregunta | Evidencia y recomendación para el grupo | Pendiente |
| --- | --- | --- |
| **P1 · Atípicos** | **22.692** filas con uso conocido, superficie positiva y EUI `>0`; **22.687** con `>0,5`. En año × uso × tamaño la mediana fue **2**. Probar mínimos de **10 / 20 / 30** deja **20.488 / 19.134 / 18.279** filas. Conservar extremos válidos. | Elegir indicador, estratos y mínimo por estabilidad y pérdida de cobertura; **20 no está adoptado**. No calcular percentil M2. |
| **P2 · Reportes** | Conservar las **28.329** filas como universo de completitud; **21.710** tienen cobertura conjunta de energía y GEI en el escenario. Distinguir campo aplicable, valor observado, faltante y cero. | Acordar aplicabilidad por campo, año y estado; documentar cambios de esquema. No llamar confiabilidad a la cobertura ni crear un puntaje sin justificación. |
| **P3 · ENERGY STAR** | Score–Site EUI: **19.637 → 19.500** al exigir uso conocido y superficie positiva. Score–GEI total y el triple: **18.595** con o sin ese contexto en el CSV auditado. | Acordar comparación por pares o triple, mantener score 1–100 y medir el sesgo de propiedades con score ausente. No extrapolar la cobertura ni calcular correlación aún. |
| **P5 · Clima** | **21.759** con ambas EUI en la misma fila y **21.581** con contexto. Mínimos **10 / 20 / 30** dejan **19.408 / 18.183 / 17.367** filas. Mantener idéntica población para ambas medidas y exigir denominador válido si después se compara un cambio relativo. | Acordar tamaño mínimo, estratos y tratamiento de ceros. Ni la coincidencia de las variantes de positividad ni M2 justifican elegir un umbral. |
| **P6 · Áreas** | Con etiqueta, uso y superficie: **22.514** para Site EUI, **21.533** para GEI total y **21.531** para intensidad GEI. Exigir el par de coordenadas resta **7** a cada escenario, pero no valida las ubicaciones. | Validar etiquetas y variantes contra un catálogo/geometría oficial antes de asignar ubicaciones. Mantener medidas separadas; no condicionar un agregado sin mapa a geocodificación no necesaria. |
| **P8 · Antigüedad y tamaño** | **23.297** con año constructivo coherente; **21.703** en el contexto conjunto con Site EUI e intensidad GEI. El año puede ser de renovación integral; el número de edificios es una señal de campus, no una clasificación validada. | Confirmar tratamiento de renovaciones, campus, tamaños y años dudosos. No crear edades ni cohortes M1. |
| **P9 · Emisiones** | **21.714** filas para GEI total no negativo, **21.533** con uso y área para composición; **3.241** ID con GEI en ≥2 años y **3.183** con al menos un par adyacente positivo. Son denominadores distintos. | Definir universo por año y tratamiento de ausencias antes de ABC o permanencia. La disponibilidad longitudinal no implica pertenencia al grupo A; no sustituir el total por M4. |

## C · Secuencia para avanzar

| Nivel | Alcance |
| --- | --- |
| **Solo aprobación del grupo** | Confirmar por pregunta las unidades, escenarios y denominadores; en P4 decidir vistas y ventanas, en P7 la canasta y su denominador, y en P10 la separación de reporte y desempeño. Registrar decisiones y disensos antes de implementar. |
| **Evidencia adicional** | Investigar los vacíos de exención de 2023 (sin inferir `false`); verificar catálogo de áreas P6; distinguir renovaciones y campus en P8; justificar mínimo de pares P1/P5 y, si se usa, estudiar sesgo por score P3 y por cobertura anual P9. |
| **Avance sin nuevas aprobaciones** | Preparar criterios de aceptación y pruebas de integridad: hash del CSV, esquema, 28.329 filas, 197.703 ausencias, claves únicas, y `candidatos + no candidatos = base` con motivos exclusivos y desgloses por año, uso y estado. Estos controles pueden diseñarse o validarse en memoria en una fase autorizada, sin cambiar datos ni aplicar C. |
| **PR #4 opcional** | M1 (edad/cohortes), M2 (percentil), M3 (proporción eléctrica), M4 (intensidad de carbono por energía) y M5 (cambio interanual de EUI) pueden revisarse por separado. No son prerequisitos para definir elegibilidad; no se adopta el mínimo de 20 ni el límite de superficie de ese PR. |
| **Antes de implementar C2B** | Obtener aprobación explícita por pregunta, con versión de regla, motivos, período y denominadores; autorizar por separado la implementación. Añadir solo indicadores trazables en memoria y comparar contra A/B, sin modificar el original ni confundir este paso con C3. |

**Próximo checkpoint recomendado:** cerrar la revisión del grupo de P4/P7/P10 y preparar, en paralelo, los casos de prueba de condiciones y denominadores para las diez preguntas. Las decisiones aún abiertas no se convierten en valores por defecto. Este documento no sustituye ni modifica la [bitácora metodológica](decisiones_metodologicas.md).
