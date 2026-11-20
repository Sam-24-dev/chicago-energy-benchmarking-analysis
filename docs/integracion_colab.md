# Integración de la exploración desde Colab

El **Grupo 3** es el equipo responsable de la exploración. El historial de Git y la revisión del equipo permiten reconocer las contribuciones sin atribuir la autoría exclusiva a una persona.

- **Referencia histórica:** `data/incoming/Exploracion_dataset.ipynb` es el archivo recibido de Kevin Matías Morocho Sani. Se conserva intacto y fuera de Git.
- **Colab compartido:** el Grupo 3 ya lo sincronizó manualmente. Según la revisión externa, sus 19 celdas fuente, incluidas las nueve de código, coinciden con la versión colaborativa `01_exploracion_grupo3.ipynb`. Las salidas guardadas no demuestran que se partió de un runtime nuevo.
- **Copia reproducible:** [`notebooks/01_exploracion.ipynb`](../notebooks/01_exploracion.ipynb) es la versión preparada para Git, sin salidas guardadas. Usar su commit para identificar los cambios y las comprobaciones.

Aplicar el procedimiento siguiente para futuras revisiones o sincronizaciones acordadas por el equipo. No sobrescribir el archivo recibido.

## Recibir y revisar la copia

1. Utilizar la versión recibida e identificada de `Exploracion_dataset.ipynb`. Si se requiere otra copia, exportarla desde **Archivo → Descargar → Descargar .ipynb** con coordinación del equipo. Conservar el archivo recibido intacto y usar otra copia de trabajo.
2. Desde una base acordada y con el árbol limpio, crear una rama de trabajo (por ejemplo, `git switch -c exploracion/integracion-colab`). Si el equipo confirma el nombre previsto, colocar la copia en `notebooks/01_exploracion.ipynb`. No sobrescribir el trabajo de otra persona.
3. Revisar todas las celdas de código y Markdown, sus salidas, los adjuntos y los metadatos del notebook y de las celdas. Quitar de la copia credenciales, rutas personales, enlaces privados de acceso y salidas voluminosas o sensibles. Sustituir rutas fijas por una ruta de entrada configurable al CSV intacto, según el [contrato de datos](contrato_datos.md). Usar permisos de Drive del equipo, sin guardar credenciales ni rutas privadas en Git.
4. Identificar al **Grupo 3 como equipo responsable** de la exploración en la celda Markdown inicial. Identificar la versión recibida, distinguir los ajustes posteriores de portabilidad y mantener trazabilidad de contribuciones mediante Git y la revisión del equipo, sin asignar autoría exclusiva. No publicar el enlace privado al Colab fuente sin aprobación del grupo.

## Validar estructura y ejecución

1. Desde la raíz, en un entorno que ya disponga de `nbformat`, validar la copia como notebook Jupyter. Este comando no ejecuta celdas ni guarda cambios:

   ```powershell
   python -B -c "import nbformat; n = nbformat.read('notebooks/01_exploracion.ipynb', as_version=nbformat.NO_CONVERT); nbformat.validate(n)"
   ```

   Un error de lectura o validación bloquea la integración hasta corregir la copia. `nbformat` es una herramienta de comprobación, no una dependencia nueva del proyecto.

2. Abrir **la copia** en un runtime nuevo de Colab, sin variables ni archivos de una sesión anterior. Dar acceso al CSV compartido mediante los permisos acordados y establecer la ruta de entrada desde una celda de configuración. Confirmar que el archivo es el acordado con el equipo.
3. Ejecutar todas las celdas de arriba abajo. Registrar la versión de la copia, SHA-256 del CSV, versiones de Python y bibliotecas, y si terminó sin errores. Si falla, corregir solo la copia y repetir desde otro runtime nuevo. Limpiar las salidas de ejecución de la versión que se subirá; no incluir el CSV, rutas privadas ni datos derivados.

## Revisar en Git

Con autorización de entrega, agregar al índice únicamente los archivos acordados y comprobar `git diff --cached --name-only` y el contenido del diff antes del commit. Publicar solo la rama de trabajo y actualizar el pull request existente hacia `main`, o abrir uno si aún no existe, según la [guía de colaboración](../CONTRIBUTING.md). Registrar el equipo responsable, las contribuciones, los cambios de portabilidad, la versión del insumo sin enlaces privados y las comprobaciones realizadas. Revisar **Files changed** con el equipo antes de fusionar. Integrar la exploración no aprueba una política de limpieza.
