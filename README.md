# Chicago Energy Benchmarking

*Building Energy Performance & Sustainability Analysis*

Proyecto de ciencia de datos del Grupo 3 de ESPOL. Estudiaremos las diferencias de desempeño energético entre propiedades comparables de Chicago, su evolución anual y geográfica, y cuánto incide la calidad de los reportes en las comparaciones.

## Project Overview

Chicago reúne reportes anuales de energía, emisiones y características de propiedades cubiertas por su programa de benchmarking. Comparar propiedades con usos y superficies similares puede dar a gestores de edificios y analistas de sostenibilidad una referencia para decidir dónde revisar los reportes o solicitar una evaluación energética más detallada.

## Business Problem

¿Cómo distinguir una propiedad que amerita revisión de una diferencia explicable por el uso, la superficie, el año o la cobertura del reporte? El estudio comparará la intensidad energética y de emisiones entre pares, y cuantificará qué parte de la fuente respalda cada comparación.

Los registros cubren propiedades sujetas al programa municipal y la cobertura cambió durante su implementación. Consumo elevado, por sí solo, no demuestra ineficiencia. Los análisis propuestos son descriptivos y el diseño no permite atribuir causas ni estimar ahorros por una intervención. Véase [Problema y objetivos](docs/problema_y_objetivos.md).

## Dataset

| Atributo | Alcance auditado |
| --- | --- |
| Organización productora | City of Chicago |
| Fuente oficial | [Chicago Energy Benchmarking · xq83-jr8c](https://data.cityofchicago.org/d/xq83-jr8c) |
| Período y frecuencia | 2014–2023, anual por año de referencia |
| Dimensiones | 28.329 filas y 30 columnas originales |
| Unidad de observación | Una propiedad o campus por año de referencia, con su estado de reporte |
| Variables categóricas | Uso principal, estado del reporte y área comunitaria |
| Variables continuas | Superficie, consumos, intensidad de uso energético y emisiones |
| Variables temporales | Año de referencia y año de construcción o renovación integral |
| Variables espaciales | Latitud, longitud, ubicación y área comunitaria |
| Calidad preliminar | ≈23,26 % de celdas faltantes sobre las 30 columnas originales. Entre las posibles causas están exenciones, campos no aplicables o incorporados en años posteriores y reportes de cobertura incompleta. |

La [auditoría B1 de la fuente y la exploración](docs/auditoria_fuente_y_exploracion.md) confirmó estas dimensiones y ausencias en la copia local. Véase el [diccionario de datos](docs/diccionario_datos.md).

## Research Objectives

**Objetivo general propuesto.** Describir diferencias de intensidad energética y de emisiones dentro de grupos de propiedades comparables, junto con la cobertura que respalda cada estimación.

**Objetivos específicos propuestos**

- Definir grupos por uso principal, superficie y año, con criterios explícitos de comparabilidad.
- Describir trayectorias anuales y contrastar los agregados con un panel de propiedades comparables en el tiempo.
- Evaluar la variación espacial y la cobertura de los indicadores por área comunitaria.
- Medir el efecto de las reglas de inclusión y de los faltantes sobre los resultados descriptivos.

Las [diez preguntas de negocio](docs/preguntas_de_negocio.md) del grupo, con sus técnicas previstas, están completas en el documento colaborativo y se reproducen en el repositorio.

## Analytical Approach

**Flujo previsto** · Adquisición → Exploración → Limpieza y transformación → Nuevas métricas → Análisis estadístico y geoespacial → Visualización → Conclusiones.

Se planea verificar el esquema y la unidad propiedad-año, documentar el tratamiento de faltantes y anomalías, y evaluar métricas derivadas con referencias técnicas. Las comparaciones mostrarán tamaño de muestra y cobertura. Para los mapas se validará la geometría y el nivel de agregación antes de crear un GeoJSON.

## Repository Structure

| Ruta | Contenido |
| --- | --- |
| `README.md` | Alcance, estado y guía de inicio. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Flujo de trabajo con Colab, ramas, commits y revisión. |
| [`requirements.txt`](requirements.txt) | Dependencias iniciales de Python. |
| [`.gitignore`](.gitignore) | Exclusiones para datos, entornos, credenciales y temporales. |
| [`data/`](data/) | Guía de adquisición y uso de datos en almacenamiento autorizado. |
| [`notebooks/`](notebooks/) | Plan de notebooks y orden de ejecución. |
| [`docs/`](docs/) | Problema, preguntas, diccionario y bitácora metodológica. |
| [`reports/figures/`](reports/figures/) | Convenciones para figuras y tablas agregadas de apoyo. |
| [`presentation/`](presentation/) | Pauta para preparar la presentación académica. |

## Getting Started

1. Con acceso al repositorio, clona con Git autenticado si trabajas localmente.

   ```bash
   git clone https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis.git
   cd chicago-energy-benchmarking-analysis
   python -m venv .venv
   ```

2. Activa el entorno virtual con `source .venv/bin/activate` en macOS o Linux, o `.venv\Scripts\Activate.ps1` en PowerShell. Instala las dependencias con `python -m pip install -r requirements.txt`. En Colab, comprueba las versiones de pandas y NumPy del runtime y utiliza el archivo de dependencias si hace falta instalarlas.
3. Exporta el CSV desde el portal oficial y sigue la [guía de datos](data/README.md) para conservar el original y configurar las rutas locales o de Drive.
4. Cuando se integren los notebooks, abre [Google Colab](https://colab.research.google.com/), elige **Archivo → Abrir cuaderno → GitHub** y usa una cuenta con acceso al repositorio privado. También puedes descargar desde GitHub la copia autorizada y abrirla con **Subir** en Colab. Ejecuta las etapas en el [orden documentado](notebooks/README.md), de arriba abajo en una sesión nueva por notebook.

Para la entrega de los insumos, consulta el [contrato de datos de la copia recibida](docs/contrato_datos.md) y la [guía de integración en Colab](docs/integracion_colab.md).

## Reproducibility

- Guarda el archivo original sin modificar y registra URL, fecha de descarga, hash SHA-256, dimensiones y alcance.
- Mantén los datos originales y procesados en Drive compartido o en las rutas locales excluidas por Git. Registra los insumos y las salidas de cada notebook.
- Documenta filtros, exclusiones, conversiones, unidades, manejo de faltantes y definiciones de métricas en la [bitácora metodológica](docs/decisiones_metodologicas.md).
- Identifica el commit y las versiones de Python y de las bibliotecas usadas en cada ejecución que se comparta.

## Project Status

**In development — Exploration integrated, business questions complete**

El Avance 1 fue registrado por el equipo mediante Google Forms. El equipo recibió y auditó el CSV. La exploración está integrada en [`notebooks/01_exploracion.ipynb`](notebooks/01_exploracion.ipynb) y se validó su ejecución completa en un entorno limpio, local y en Colab. Las diez preguntas de negocio están redactadas y las cinco [métricas nuevas](docs/metricas_nuevas.md) están definidas y calculadas sobre el CSV original en [`notebooks/02b_metricas.ipynb`](notebooks/02b_metricas.ipynb). Quedan pendientes la limpieza, el recálculo de las métricas sobre los datos limpios, el análisis, las visualizaciones y la presentación.

## Team

Grupo 3 · Ingeniería en Computación

- Samir Leonardo Caizapasto Hernández
- Kevin Matías Morocho Sani
- Luis Alberto Luna Arana

## References and Attribution

- City of Chicago. [Chicago Energy Benchmarking](https://data.cityofchicago.org/d/xq83-jr8c) y [metadatos oficiales](https://data.cityofchicago.org/api/views/xq83-jr8c).
- City of Chicago. Los metadatos indican *See Terms of Use*. Revisar los [términos del Data Portal](https://www.chicago.gov/city/en/narr/foia/data_disclaimer.html) antes de redistribuir datos o publicar derivados. La licencia del código del equipo queda pendiente de acuerdo.

## Academic Context

Escuela Superior Politécnica del Litoral (ESPOL), Ecuador · Introducción a la Ciencia de Datos (CCPG1047) · PAO 2026-II · Paralelo 1 · Verónica Duarte M., PhD · Proyecto del primer parcial.
