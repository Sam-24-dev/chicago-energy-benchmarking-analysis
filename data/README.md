# Datos del proyecto

1. Abre [Chicago Energy Benchmarking](https://data.cityofchicago.org/d/xq83-jr8c), elige **Export** y descarga el CSV. Consulta [los metadatos oficiales](https://data.cityofchicago.org/api/views/xq83-jr8c) para verificar el esquema y el año de referencia.
2. Conserva el archivo intacto en `data/raw/` si trabajas localmente, o en la carpeta de originales del Drive compartido del equipo. Registra fecha y hora de descarga con zona horaria, nombre, SHA-256, número de filas y columnas, y cualquier criterio aplicado al exportar.
3. Escribe transformaciones en `data/processed/` o en una carpeta separada de Drive. Documenta el commit, el insumo y la salida de cada etapa. Configura las rutas del runtime fuera del código versionado si contienen información privada.

Git excluye el contenido de `data/` salvo esta guía. Los originales y los procesados permanecen fuera del repositorio. Una tabla agregada pequeña podrá documentarse junto a la figura correspondiente tras revisar contenido y atribución.

La fuente indica *See Terms of Use*. Consultar las condiciones de la Ciudad antes de redistribuir datos o resultados derivados. [Términos del Data Portal](https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html).
