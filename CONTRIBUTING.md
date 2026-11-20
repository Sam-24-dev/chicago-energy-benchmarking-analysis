# Colaborar en el Grupo 3

- Acordar quién edita cada notebook antes de empezar. Si otra persona lo está editando, trabajar en documentación o en un notebook distinto. Esto reduce los conflictos en el formato de Jupyter.
- Usar nombres en minúsculas y con guiones bajos. Conservar el prefijo numérico de la etapa y añadir títulos Markdown, contexto de cada bloque, supuestos y unidades.
- Partir de la versión más reciente de `main`. Para un cambio, crear una rama corta, por ejemplo `exploracion/cobertura`, desde el selector de ramas de GitHub o con `git switch -c exploracion/cobertura` tras actualizar `main` si se trabaja localmente.
- En Colab, trabajar con una copia acordada. Cuando esté habilitado el acceso a GitHub, guardar la copia en la rama de trabajo mediante **Archivo → Guardar una copia en GitHub** si la interfaz lo permite. Como alternativa, descargar el `.ipynb` y subirlo a esa rama desde GitHub.
- Hacer commits pequeños con mensajes que describan el cambio. Antes de subir, revisar los archivos y salidas de celdas, eliminar resultados que expongan datos o rutas privadas y excluir credenciales, archivos temporales y datasets.
- Abrir un pull request hacia `main`. Describir cambios, comprobaciones, dependencias y decisiones metodológicas. Revisar **Files changed** con otra persona y confirmar que la versión más reciente del notebook del compañero está incorporada antes de fusionar. Si hay conflicto en un notebook, coordinar una versión base y volver a aplicar las celdas necesarias. Evitar fusionar automáticamente el JSON del notebook.

Colab es el entorno principal. El trabajo local es opcional. Añadir bibliotecas a `requirements.txt` cuando exista un uso concreto y se haya probado.
