# Notebooks

Orden previsto una vez incorporados los archivos.

| Etapa | Propósito | Insumo y salida esperada |
| --- | --- | --- |
| `01_exploracion.ipynb` | Verificar esquema, cobertura anual, unidad propiedad-año, estados, distribuciones y faltantes. | Exportación original → diagnóstico y criterios para revisar. |
| `02_limpieza_transformacion.ipynb` | Aplicar reglas acordadas y documentar variables derivadas, unidades y cobertura después de cada decisión. | Original y reglas aprobadas → datos procesados fuera de Git. |
| `02b_metricas.ipynb` | Calcular las cinco métricas nuevas con sus filtros, cobertura y referencias. Ver [métricas nuevas](../docs/metricas_nuevas.md). | Original → tabla `metricas` por `Row_ID`; se recalculará sobre los datos limpios. |
| `03_analisis_visualizacion.ipynb` | Responder las preguntas acordadas con resúmenes, comparaciones históricas, visualizaciones y análisis geoespacial. | Datos procesados → figuras, tablas agregadas y conclusiones. |

La copia integrada de [la exploración del Grupo 3](01_exploracion.ipynb) conserva el orden y los cálculos de la versión exploratoria recibida. Las salidas se regeneran al ejecutar todas las celdas en orden; la copia destinada a Git no las guarda.

- **Local:** con las dependencias de [`requirements.txt`](../requirements.txt) disponibles, seleccione el kernel y ejecute el notebook desde la raíz o `notebooks/`. La celda de carga busca el CSV en `data/raw/`, verifica el SHA-256 y permite configurar otra ubicación con `CSV_PATH`.
- **Colab:** en un runtime nuevo, cargue manualmente el CSV exacto desde **Archivos**. Si la ruta no se detecta, configure `CSV_PATH` antes de ejecutar. El notebook no descarga datos ni necesita rutas privadas versionadas.
- **Validación local C1: PASS.** Las nueve celdas de código se ejecutaron en un kernel nuevo desde `notebooks/` con Python 3.14.0, pandas 2.3.3 y Matplotlib 3.10.7. Se reprodujeron los recuentos de la [auditoría B1](../docs/auditoria_fuente_y_exploracion.md) y se generaron dos gráficos.
- **Colab compartido (C1-R4):** el Grupo 3 sincronizó manualmente la versión colaborativa e informó que reinició el entorno antes de cargar el CSV original y ejecutar el notebook.
- **Evidencia de Colab:** la revisión posterior de las salidas guardadas encontró nueve celdas de código con ejecuciones consecutivas, sin errores registrados y con resultados que coinciden con B1. El diagnóstico temporal registró 28.329 filas, 30 columnas, Python 3.13.18, pandas 2.2.3 y Matplotlib 3.10.0. Las salidas respaldan la ejecución y los resultados, pero no permiten comprobar de forma independiente el reinicio informado. La celda temporal no forma parte del notebook versionado.

Cada notebook debe identificar al equipo responsable, el objetivo, los datos de entrada, las versiones probadas y las salidas esperadas. Las contribuciones individuales se pueden consultar en el historial y la revisión de Git, sin asignar autoría exclusiva al notebook compartido.
