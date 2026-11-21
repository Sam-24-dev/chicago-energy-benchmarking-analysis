# C2 — Plan de limpieza para revisión del Grupo 3

**Estado: cobertura C2A-R3 contrastada con las diez preguntas definitivas; ninguna regla de exclusión o imputación aprobada.** El [notebook C2A](../notebooks/02_limpieza_transformacion.ipynb) mantiene en memoria las 28.329 filas y 30 columnas de la copia auditada. El [contrato](contrato_datos.md) fija formatos y unidades; [B1](auditoria_fuente_y_exploracion.md) conserva la evidencia de origen. Este plan registra qué decisiones faltan, no sustituye esos documentos ni la [bitácora](decisiones_metodologicas.md).

## Qué puede hacerse sin cambiar el universo

- Interpretar las 20 columnas numéricas según su formato, preservar `ID`, `Row_ID` y `ZIP Code` como texto, e impedir que la conversión introduzca nuevas ausencias. En C2A se conservaron las 849.870 celdas y su patrón de 197.703 ausencias (23,2627 %).
- Revisar `faltantes_por_grupo` e `impacto_por_grupo` para comparar año, estado y tipo, incluido el tipo ausente. Usar el número de filas del grupo como denominador; no comparar recuentos entre grupos de distinto tamaño sin mostrar el porcentaje.
- Distinguir ausencia observada de un campo aún no incorporado. En las 7.278 filas de 2014–2017 faltan el agua, la calificación de Chicago y su indicador de exención; eso es consistente con la incorporación de esos campos en 2018. No extrapolar esa explicación a otros faltantes ni reemplazarlos por ceros.

## Reglas candidatas y exposición

| Regla candidata (pendiente) | Columnas y evidencia | Impacto potencial y riesgo |
| --- | --- | --- |
| Exigir que la métrica elegida esté informada, no descartar R1 globalmente. | Cuatro consumos de C1, Site EUI y emisiones: R1 = 5.257/28.329 (18,5570 %). | Quitar R1 en bloque perdería cobertura útil para describir estados y faltantes, especialmente en años con menor reporte. |
| Exigir solo los campos necesarios para cada pregunta. | Área, tipo, Site EUI, emisiones: R2 = 1.362/28.329 (4,8078 % adicionales). En 982/1.362 solo faltan emisiones entre los campos clave y Site EUI es positiva. | Un requisito de emisiones en una pregunta exclusivamente de energía podría reducir cobertura sin aportar validez. |
| Revisar negativos y valores de umbral antes de decidir si se anotan o excluyen. | R3 = 15/28.329 (0,0529 % adicionales). Entre las 21.710 filas que llegan a R3: 10 por consumos negativos, cuatro por Site EUI ≤ 0,5 y una por área < 5.000 pies². Emisiones ≤ 0 y tipo `Not Available` no añaden casos R3. | No declarar error por un umbral. Revisar signo, unidades, escala y aplicabilidad; ver *brutas* y *en_R3* en el notebook para no sumar solapamientos. |
| Separar estado de reporte y alcance definido por la pregunta. | `Reporting Status`, año y tipo: 2.243/3.438 marcadas en 2019 (65,24 %); `Not Covered 2024` tiene 312 filas. | Excluir estados sin estratificar altera la composición por año y tipo. Una etiqueta no prueba por sí sola que la fila quede fuera de todo análisis. |
| Validar el cruce geográfico antes de consolidar áreas o acotar mapas. | `Community Area`, `Latitude`, `Longitude`: 157 etiquetas crudas, 80 tras mayúsculas; dos pares de 28.314 fuera de la caja; una etiqueta de Bedford Park. | La caja no es una frontera municipal. Confirmar nomenclatura, geometrías y tratamiento de falta de coordenadas; no añadir estas alertas al porcentaje marcado. |
| Examinar sensibilidad sin eliminar extremos o discrepancias automáticamente. | Cinco consumos, área, Site EUI y emisiones: 2.368/22.692 alertas EUI, con consumos parciales en todas las razones evaluadas; 856 extremos de Site EUI y 1.330 de emisiones, cada uno sobre 21.695 observaciones de la base no marcada. | Una suma parcial o un IQR no demuestran error. Revisar la fuente y comparar muestras de cada pregunta antes de decidir; no sumar alertas superpuestas. |

**Marcas, no ruido definitivo:** 6.634/28.329 = **23,4177 %**. Descartarlas todas reduciría el universo a 21.695 filas, sin demostrar que esas sean las elegibles. En C2A se descartaron **0 filas**. Para medir ruido no utilizable en C2B, primero definir una pregunta, su universo pertinente y los criterios de elegibilidad; solo entonces dividir el número de exclusiones justificadas por ese universo y documentar los solapamientos.

## Qué queda para C2B

- **Elegibilidad por pregunta:** la [matriz C2A-R3](matriz_cobertura_preguntas_C2.md) usa las diez preguntas definitivas de `origin/main:docs/preguntas_de_negocio.md`. Separa **A** (presencia), **B** (consistencia técnica) y **C** (elegibilidad pendiente); no usa R1–R3 para descartar filas.
- **Comparabilidad energética (P4, P5, P7 y P8):** acordar cortes, panel fijo y pares consecutivos; usar la misma población para los dos rankings climáticos; definir canastas y denominadores sin imputar combustibles; y separar edad disponible de análisis por uso y tamaño.
- **Emisiones y estrellas (P9 y P10):** acordar el universo de concentración por año, composición y permanencia del grupo A. Separar cero por falta de reporte o información obligatoria de calificaciones 1–4; definir cambios comparables y mejora sostenida con evidencia intermedia. Aquí no se ejecutan ABC, rankings, trayectorias ni las métricas del PR #4.
- **Aprobación del equipo:** validar significado de ceros, negativos, estados y ausencias no aplicables; decidir el cruce de áreas y el tratamiento de alertas. Registrar en la [bitácora](decisiones_metodologicas.md) el criterio por pregunta, la evidencia, las filas afectadas, los denominadores antes y después y el sesgo posible antes de generar datos procesados.
