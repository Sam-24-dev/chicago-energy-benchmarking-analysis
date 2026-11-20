# Contrato de datos: copia recibida

La fuente de referencia es [Chicago Energy Benchmarking](https://data.cityofchicago.org/d/xq83-jr8c), publicada por la Ciudad de Chicago (identificador del portal: `xq83-jr8c`). La copia recibida del equipo se verificó localmente: **28.329 registros, 30 columnas y años de referencia 2014–2023**. El hash identifica la copia auditada, no acredita cuándo se exportó ni con qué filtros.

## Archivo y rutas

- **Original recibido:** `data/raw/Chicago_Energy_Benchmarking_20261119.csv` (7.948.869 bytes).
- **SHA-256:** `29ae8388a20c6a3b6e1b3159801756392a87b53c377b4c253a1c1b0af0523fe4`, coincide con la referencia facilitada. Mantener el archivo intacto.
- **Datos procesados:** `data/processed/`, separados del original. Ambas rutas están excluidas por [.gitignore](../.gitignore). En Colab, usar la ubicación autorizada del equipo; consultar la [guía de datos](../data/README.md).

## Unidad, identificadores y esquema verificado

Cada fila corresponde a una propiedad o campus en un año de referencia, con su estado de reporte. En esta copia, no hay faltantes en `ID`, `Data Year` ni `Row_ID`; el par `(ID, Data Year)` y `Row_ID` son únicos. Los 28.329 valores de `Row_ID` siguen `Data Year-ID`. `ID` contiene dígitos, pero se trata como identificador, no como magnitud.

Los 30 encabezados del CSV, agrupados por función. Las definiciones y nombres de API están en el [diccionario](diccionario_datos.md).

| Grupo | Encabezados y tipos lógicos |
| --- | --- |
| Claves | `Data Year` (entero), `ID` y `Row_ID` (identificadores). |
| Identificación y estado | `Property Name`, `Reporting Status`, `Address`, `ZIP Code`, `Community Area`, `Primary Property Type` (texto). |
| Edificios | `Gross Floor Area - Buildings (sq ft)` (pies cuadrados), `Year Built` y `# of Buildings` (enteros cuando se informan). |
| Calificaciones y agua | `Chicago Energy Rating` (estrellas; admite fracciones), `Exempt From Chicago Energy Rating` (booleano representado por `true` o `false`), `ENERGY STAR Score` (entero), `Water Use (kGal)` (miles de galones). |
| Consumos | `Electricity Use (kBtu)`, `Natural Gas Use (kBtu)`, `District Steam Use (kBtu)`, `District Chilled Water Use (kBtu)`, `All Other Fuel Use (kBtu)` (kBtu anuales). |
| Intensidades energéticas | `Site EUI (kBtu/sq ft)`, `Source EUI (kBtu/sq ft)`, `Weather Normalized Site EUI (kBtu/sq ft)`, `Weather Normalized Source EUI (kBtu/sq ft)` (kBtu por pie cuadrado). |
| Emisiones | `Total GHG Emissions (Metric Tons CO2e)` (toneladas métricas de CO₂e), `GHG Intensity (kg CO2e/sq ft)` (kg de CO₂e por pie cuadrado). |
| Geografía | `Latitude`, `Longitude` (grados decimales) y `Location` (texto con par `(latitud, longitud)`, en ese orden y con punto decimal). |

**Formato comprobado:** UTF-8 sin BOM, delimitador coma y comillas dobles para campos que las requieren. En las magnitudes auditadas se usa punto para miles y coma decimal: el campo CSV `"400.491,8"` representa `400491.8`. `Latitude` y `Longitude` usan coma decimal sin separador de miles; `Location` tiene su propia representación. Interpretar por columna: no retirar puntos globalmente ni convertir celdas vacías en cero. Conservar `ZIP Code` como texto.

## Entradas y salidas previstas

| Notebook previsto | Entrada | Salida |
| --- | --- | --- |
| `01_exploracion.ipynb` | CSV intacto de `data/raw/` o equivalente en Drive. | Diagnóstico de esquema y cobertura, y hallazgos para revisión; no reemplaza el CSV. |
| `02_limpieza_transformacion.ipynb` | El mismo CSV y reglas aprobadas a partir del diagnóstico. | Datos procesados fuera de Git y rastro de las reglas aplicadas. |
| `03_analisis_visualizacion.ipynb` | Datos procesados y criterios de elegibilidad por pregunta. | Tablas agregadas, figuras y conclusiones. |

Consultar el [plan de notebooks](../notebooks/README.md) y el [procedimiento de integración en Colab](integracion_colab.md).

## Controles de recepción y pendientes

- Desde la raíz, usar `Get-FileHash -Algorithm SHA256 -LiteralPath 'data/raw/Chicago_Energy_Benchmarking_20261119.csv'` para contrastar otra copia. Verificar formato, 30 encabezados únicos, cobertura anual y claves sin omitir filas. El detalle de esta ejecución está en la [auditoría B1](auditoria_fuente_y_exploracion.md).
- **Pendientes:** confirmar fecha y hora de exportación, zona horaria, filtros de descarga, procedencia concreta de la entrega y ubicación compartida autorizada. La fecha del nombre del archivo no prueba la fecha de exportación.
- La clasificación de Matías se reprodujo como diagnóstico, **no como regla de exclusión**. La elegibilidad se decide por pregunta. Registrar en la [bitácora metodológica](decisiones_metodologicas.md) la evidencia, el denominador y el efecto de cada regla que se acuerde.
