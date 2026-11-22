# Notebooks

Los notebooks 01, 02 y 03 constituyen la secuencia de análisis; 02b calcula métricas adicionales a partir del CSV original.

| Etapa | Propósito | Insumo y salida esperada |
| --- | --- | --- |
| `01_exploracion.ipynb` | Verificar esquema, cobertura anual, unidad propiedad-año, estados, distribuciones y faltantes. | Exportación original → diagnóstico y criterios para revisar. |
| `02_limpieza_transformacion.ipynb` | Aplicar reglas acordadas y documentar variables derivadas, unidades y cobertura después de cada decisión. | Original y criterios documentados → datos procesados fuera de Git. |
| `02b_metricas.ipynb` | Calcular cinco métricas adicionales con fuentes y condiciones específicas. | CSV original → métricas en memoria, identificadas por Row_ID; no se incorporan automáticamente a SQLite. |
| `03_analisis_visualizacion.ipynb` | Responder las preguntas acordadas con resúmenes, comparaciones históricas, visualizaciones y comparación de áreas comunitarias declaradas. | Datos procesados → figuras, tablas agregadas y conclusiones. |

La copia integrada de [la exploración del Grupo 3](01_exploracion.ipynb) conserva el orden y los cálculos de la versión exploratoria recibida. Las salidas se regeneran al ejecutar todas las celdas en orden; la copia destinada a Git no las guarda.

- **Local:** con las dependencias de [`requirements.txt`](../requirements.txt) disponibles, seleccione el kernel y ejecute el notebook desde la raíz o `notebooks/`. La celda de carga busca el CSV en `data/raw/`, verifica el SHA-256 y permite configurar otra ubicación con `CSV_PATH`.
- **Colab:** en un runtime nuevo, cargue manualmente el CSV exacto desde **Archivos**. Si la ruta no se detecta, configure `CSV_PATH` antes de ejecutar. El notebook no descarga datos ni necesita rutas privadas versionadas.
- **Validación local de la exploración.** Las nueve celdas de código se ejecutaron en un kernel nuevo desde `notebooks/` con Python 3.14.0, pandas 2.3.3 y Matplotlib 3.10.7. Se reprodujeron los recuentos de la [auditoría de la fuente](../docs/auditoria_fuente_y_exploracion.md) y se generaron dos gráficos.
- **Exploración en Colab:** el Grupo 3 sincronizó manualmente la versión colaborativa e informó que reinició el entorno antes de cargar el CSV original y ejecutar el notebook.
- **Evidencia de Colab:** la revisión posterior de las salidas guardadas encontró nueve celdas de código con ejecuciones consecutivas, sin errores registrados y con resultados que coinciden con la auditoría exploratoria. El diagnóstico temporal registró 28.329 filas, 30 columnas, Python 3.13.18, pandas 2.2.3 y Matplotlib 3.10.0. Las salidas respaldan la ejecución y los resultados, pero no permiten comprobar de forma independiente el reinicio informado. La celda temporal no forma parte del notebook versionado.

Cada notebook debe identificar al equipo responsable, el objetivo, los datos de entrada, las versiones probadas y las salidas esperadas. Las contribuciones individuales se pueden consultar en el historial y la revisión de Git, sin asignar autoría exclusiva al notebook compartido.


## Notebook 02: procesamiento final

Ejecutar `02_limpieza_transformacion.ipynb` secuencialmente con el CSV auditado. El notebook comprueba su SHA-256, conserva las 28.329 filas y genera `data/processed/chicago_c2c.sqlite3` y `manifiesto_c2c.json`. Las salidas se ignoran en Git. No sobreescribe archivos existentes: para una nueva ejecución elegir otro directorio mediante la variable de entorno `C2C_OUTPUT_DIR` antes de arrancar el kernel.

Para Colab, descargue el archivo versionado [02_limpieza_transformacion.ipynb](02_limpieza_transformacion.ipynb) y súbalo a Colab junto con el CSV original. Ejecute las celdas en orden; si el CSV no se detecta, configure CSV_PATH. La copia que el procesamiento puede generar en data/processed es una salida local ignorada por Git, no un archivo publicado. Descargue SQLite y el manifiesto antes de reiniciar el entorno. No se ha verificado una ejecución real de este procesamiento en Colab.

### Contrato para Notebook 03

Abrir SQLite con `sqlite3.connect("data/processed/chicago_c2c.sqlite3")`. Consultar `maestro_propiedad_anio` (30 campos originales), `indicadores_propiedad_anio` (clave `Row_ID`), `indicadores_por_id` (clave `escenario, ID`) e `indicadores_id_ventana` (clave `escenario, desde, hasta, ID`). El manifiesto describe SHA de entrada y salida, versiones, esquema y denominadores; restaurar los tipos pandas indicados allí. Las selecciones son criterios operativos documentados del estudio; su alcance y sus limitaciones se explican en los notebooks. `Community Area` es declarada y las coordenadas no validan la ubicación. Las métricas M1–M5 de 02b se calculan por separado y no se integran en SQLite ni en Notebook 03.


## Notebook 03: análisis P1–P10

Primero ejecutar Notebook 02 con el CSV original; luego ejecutar `03_analisis_visualizacion.ipynb`. Por defecto, Notebook 03 busca primero `data/processed/` (salida predeterminada de Notebook 02) y después `data/processed/c2c_final/`; para otra ubicación definir la variable de entorno `C2C_DIR` antes de iniciar el kernel. `REPORTS_DIR` permite cambiar dónde se escriben el resumen y las figuras. Notebook 03 verifica el SHA del SQLite contra el manifiesto y restaura los tipos declarados.

En Colab ejecutar Notebook 02 y apuntar `C2C_DIR` a la carpeta que contiene `chicago_c2c.sqlite3` y `manifiesto_c2c.json`; descargar los resultados antes de finalizar la sesión. No se ha ejecutado este flujo en Colab. Las selecciones son criterios operativos documentados y no constituyen estándares oficiales.

Notebook 03 incluye ampliaciones P8 y P10, gráficos facetados y pruebas C3 focalizadas. Los criterios operativos y sus limitaciones se explican en el análisis. La información estadística y las limitaciones de cada pregunta se presentan en el notebook.

El estudio se organiza en exploración (01), procesamiento no destructivo (02) y análisis por pregunta (03). Las etiquetas comunitarias normalizadas no validan ubicaciones. Los registros originales y las figuras conservan sus unidades y trazabilidad.
