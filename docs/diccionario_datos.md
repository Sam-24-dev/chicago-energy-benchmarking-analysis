# Diccionario de datos

Fuente primaria. [Chicago Energy Benchmarking](https://data.cityofchicago.org/d/xq83-jr8c) · City of Chicago. Los identificadores de API y tipos de las 30 columnas proceden de los [metadatos oficiales](https://data.cityofchicago.org/api/views/xq83-jr8c). El CSV usa encabezados de presentación y puede inferir tipos distintos al importarse.

| Campo de API | Tipo en el portal | Significado y unidad |
| --- | --- | --- |
| `data_year` | Número | Año calendario al que corresponden los datos. |
| `id` | Número | Identificador municipal de la propiedad, recurrente entre años. |
| `property_name` | Texto | Nombre oficial o habitual de la propiedad. |
| `reporting_status` | Texto | Estado del reporte de la propiedad en el año de referencia. |
| `address` | Texto | Dirección de la propiedad. |
| `zip_code` | Texto | Código postal de la propiedad. Conservar como texto. |
| `chicago_energy_rating` | Número | Calificación municipal de 0 a 4 estrellas. Campo incorporado en 2018. |
| `exempt_from_chicago_energy_rating` | Casilla | Indicador de exención del programa de calificación. Campo incorporado en 2018. |
| `community_area` | Texto | Área comunitaria de Chicago donde se ubica la propiedad. |
| `primary_property_type` | Texto | Uso primario de la propiedad según Portfolio Manager. |
| `gross_floor_area_buildings_sq_ft` | Número | Superficie interior bruta del inmueble en pies cuadrados, con exclusión de estacionamiento interior según la ficha. |
| `year_built` | Número | Año de construcción o de renovación integral. |
| `of_buildings` | Número | Cantidad de edificios incluidos en el reporte. Una propiedad puede reportar como campus. |
| `water_use_kgal` | Número | Agua del año de referencia, en miles de galones. Campo incorporado en 2018. |
| `energy_star_score` | Número | Puntaje ENERGY STAR de 1 a 100. |
| `electricity_use_kbtu` | Número | Electricidad anual consumida en la propiedad, en kBtu. |
| `natural_gas_use_kbtu` | Número | Consumo anual de gas natural suministrado por la red, en kBtu. |
| `district_steam_use_kbtu` | Número | Consumo anual de vapor distrital, en kBtu. |
| `district_chilled_water_use_kbtu` | Número | Consumo anual de agua helada distrital, en kBtu. |
| `all_other_fuel_use_kbtu` | Número | Consumo anual de los otros combustibles, en kBtu. |
| `site_eui_kbtu_sq_ft` | Número | Energía consumida en sitio dividida por área bruta, en kBtu/pie². |
| `source_eui_kbtu_sq_ft` | Número | Intensidad energética en fuente, incluidas pérdidas de generación, transmisión y distribución, en kBtu/pie². |
| `weather_normalized_site_eui_kbtu_sq_ft` | Número | Intensidad en sitio normalizada al clima medio de 30 años, en kBtu/pie². |
| `weather_normalized_source_eui_kbtu_sq_ft` | Número | Intensidad en fuente normalizada al clima medio de 30 años, en kBtu/pie². |
| `total_ghg_emissions_metric_tons_co2e` | Número | Emisiones totales de GEI asociadas al consumo energético, en toneladas métricas de CO₂e. |
| `ghg_intensity_kg_co2e_sq_ft` | Número | Intensidad de emisiones de GEI por superficie, en kg CO₂e/pie². |
| `latitude` | Número | Latitud de la propiedad. |
| `longitude` | Número | Longitud de la propiedad. |
| `location` | Ubicación | Campo geográfico del portal para mapear la propiedad. |
| `row_id` | Texto | Identificador de fila formado por año de referencia e identificador de la propiedad. |

`kBtu` significa miles de unidades térmicas británicas. EUI es la intensidad del uso de energía y GEI se refiere a gases de efecto invernadero.

## Validaciones previstas

- Contrastar la unicidad de `row_id` y del par `id`, `data_year` en la exportación utilizada.
- Conservar las etiquetas originales de estado. Antes de agruparlas, comprobar su correspondencia con los estados definidos en la ficha y su cobertura anual. La fuente omite los no reportantes hasta 2017. Una calificación municipal de cero identifica falta de reporte o de información requerida según la ficha.
- Conservar unidades y diferenciar faltantes de ceros observados. Verificar, por campo, en qué años era esperable encontrar información.
- Medir cobertura geográfica y contrastar pares de coordenadas con `location`. Documentar el orden longitud-latitud, la referencia espacial y cualquier unión territorial al generar GeoJSON.
