# Notebooks

Orden previsto una vez incorporados los archivos.

| Etapa | Propósito | Insumo y salida esperada |
| --- | --- | --- |
| `01_exploracion.ipynb` | Verificar esquema, cobertura anual, unidad propiedad-año, estados, distribuciones y faltantes. | Exportación original → diagnóstico y criterios para revisar. |
| `02_limpieza_transformacion.ipynb` | Aplicar reglas acordadas y documentar variables derivadas, unidades y cobertura después de cada decisión. | Original y reglas aprobadas → datos procesados fuera de Git. |
| `03_analisis_visualizacion.ipynb` | Responder las preguntas acordadas con resúmenes, comparaciones históricas, visualizaciones y análisis geoespacial. | Datos procesados → figuras, tablas agregadas y conclusiones. |

La copia de integración de [la exploración de Matías](01_exploracion.ipynb) conserva el orden y los cálculos de la entrega original. Las salidas se regeneran al ejecutar todas las celdas en orden; la copia destinada a Git no las guarda.

- **Local:** con las dependencias de [`requirements.txt`](../requirements.txt) disponibles, seleccione el kernel y ejecute el notebook desde la raíz o `notebooks/`. La celda de carga busca el CSV en `data/raw/`, verifica el SHA-256 y permite configurar otra ubicación con `CSV_PATH`.
- **Colab:** en un runtime nuevo, cargue manualmente el CSV exacto desde **Archivos**. Si la ruta no se detecta, configure `CSV_PATH` antes de ejecutar. El notebook no descarga datos ni necesita rutas privadas versionadas.
- **Validación C1:** las 9 celdas de código se ejecutaron en un kernel nuevo desde `notebooks/` con Python 3.14.0, pandas 2.3.3 y Matplotlib 3.10.7; se reprodujeron los recuentos de la [auditoría B1](../docs/auditoria_fuente_y_exploracion.md) y se generaron dos gráficos. La ejecución en Colab sigue pendiente.

Cada notebook debe indicar autoría, objetivo, datos de entrada, versiones probadas y salidas esperadas.
