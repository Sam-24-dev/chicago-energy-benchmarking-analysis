# Integración de la exploración desde Colab

Aplicar este procedimiento **cuando Matías entregue la copia y el equipo autorice la integración**. El notebook original de Matías permanece intacto en su Colab; la revisión, los cambios de rutas y la ejecución se hacen sobre una copia.

## Recibir y revisar la copia

1. Pedir a Matías una versión identificada de `Exploracion_dataset.ipynb`. Puede entregar el `.ipynb` o exportarlo desde **Archivo → Descargar → Descargar .ipynb**. Conservar la entrega original sin cambios y usar una copia de trabajo.
2. Desde una base acordada y con el árbol limpio, crear una rama de trabajo (por ejemplo, `git switch -c exploracion/integracion-colab`). Si el equipo confirma el nombre previsto, colocar la copia en `notebooks/01_exploracion.ipynb`. No sobrescribir el trabajo de otra persona.
3. Revisar todas las celdas de código y Markdown, sus salidas, los adjuntos y los metadatos del notebook y de las celdas. Quitar de la copia credenciales, rutas personales, enlaces privados de acceso y salidas voluminosas o sensibles. Sustituir rutas fijas por una ruta de entrada configurable al CSV intacto, según el [contrato de datos](contrato_datos.md). Usar permisos de Drive del equipo, sin guardar credenciales ni rutas privadas en Git.
4. Conservar a Matías como autor de la exploración en una celda Markdown inicial. Identificar la versión recibida y distinguir sus aportes de los ajustes de integración. Coordinar con él la revisión; no publicar el enlace privado al original sin su autorización.

## Validar estructura y ejecución

1. Desde la raíz, en un entorno que ya disponga de `nbformat`, validar la copia como notebook Jupyter. Este comando no ejecuta celdas ni guarda cambios:

   ```powershell
   python -B -c "import nbformat; n = nbformat.read('notebooks/01_exploracion.ipynb', as_version=nbformat.NO_CONVERT); nbformat.validate(n)"
   ```

   Un error de lectura o validación bloquea la integración hasta corregir la copia. `nbformat` es una herramienta de comprobación, no una dependencia nueva del proyecto.

2. Abrir **la copia** en un runtime nuevo de Colab, sin variables ni archivos de una sesión anterior. Dar acceso al CSV compartido mediante los permisos acordados y establecer la ruta de entrada desde una celda de configuración. Confirmar que el archivo es el acordado con el equipo.
3. Ejecutar todas las celdas de arriba abajo. Registrar la versión de la copia, SHA-256 del CSV, versiones de Python y bibliotecas, y si terminó sin errores. Si falla, corregir solo la copia y repetir desde otro runtime nuevo. Limpiar las salidas de ejecución de la versión que se subirá; no incluir el CSV, rutas privadas ni datos derivados.

## Revisar en Git

Con autorización de entrega, agregar solo el notebook revisado (`git add -- notebooks/01_exploracion.ipynb`) y comprobar `git diff --cached --name-only` y el contenido del diff antes del commit. Publicar la rama y abrir un pull request hacia `main` según la [guía de colaboración](../CONTRIBUTING.md). Incluir autoría, cambios de portabilidad, versión del insumo sin enlaces privados y comprobaciones realizadas. Revisar **Files changed** con Matías y el equipo antes de fusionar. La integración de la exploración no aprueba sus propuestas de limpieza.
