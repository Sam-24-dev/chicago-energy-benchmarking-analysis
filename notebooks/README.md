# Notebooks

Orden previsto una vez incorporados los archivos.

| Etapa | Propósito | Insumo y salida esperada |
| --- | --- | --- |
| `01_exploracion.ipynb` | Verificar esquema, cobertura anual, unidad propiedad-año, estados, distribuciones y faltantes. | Exportación original → diagnóstico y criterios para revisar. |
| `02_limpieza_transformacion.ipynb` | Aplicar reglas acordadas y documentar variables derivadas, unidades y cobertura después de cada decisión. | Original y reglas aprobadas → datos procesados fuera de Git. |
| `03_analisis_visualizacion.ipynb` | Responder las preguntas acordadas con resúmenes, comparaciones históricas, visualizaciones y análisis geoespacial. | Datos procesados → figuras, tablas agregadas y conclusiones. |

Matías ya inició `Exploracion_dataset.ipynb` en Colab. El original sigue siendo la referencia de su trabajo hasta que el grupo acuerde su incorporación. El plan es que Matías conserve el original en Drive, prepare una copia en una rama y revise con el grupo entradas, salidas privadas y celdas antes de decidir el nombre final e integrarla mediante un pull request.

Cada notebook debe indicar autoría, objetivo, datos de entrada, versiones probadas y salidas esperadas. En Colab, documentar cómo configurar el acceso a Drive y verificar la ejecución secuencial en un runtime limpio cuando el equipo complete cada etapa.
