# Bitácora metodológica

Usar fechas ISO `AAAA-MM-DD`. Agregar una fila al acordar o revisar una regla. La evidencia puede apuntar a documentación primaria, un commit, un notebook o un resumen de validación. Registrar las filas y columnas afectadas, el denominador y el efecto en los indicadores cuando corresponda.

| Fecha | Decisión | Justificación | Evidencia | Consecuencias | Estado |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | Documentar el alcance auditado de 2014–2023 y conservar la unidad propiedad o campus por año. | El seguimiento longitudinal necesita distinguir propiedad y año. | [Ficha oficial](https://data.cityofchicago.org/d/xq83-jr8c) y [diccionario](diccionario_datos.md). | Verificar identificadores y cobertura antes de construir el panel. | Registrada. Validación del archivo pendiente. |
| 2026-11-19 | Conservar originales y procesados fuera de Git. | Preservar la integridad de la fuente y permitir reconstruir las transformaciones. | [Guía de datos](../data/README.md) y [reglas de exclusión](../.gitignore). | Registrar versión y hash de entrada antes de transformar. | Configuración inicial aplicada. |
| 2026-11-19 | Separar las ausencias explicables por el esquema de las que necesitan investigación. | Hay campos incorporados en 2018, exenciones y cobertura variable de reportes. | [Metadatos oficiales](https://data.cityofchicago.org/api/views/xq83-jr8c). | Documentar causas y denominadores antes de definir exclusiones o imputaciones. | Propuesta para revisión. |
| AAAA-MM-DD | Regla y variables afectadas | Motivo y alternativas consideradas | Fuente o comprobación | Filas afectadas, unidad y efecto en comparabilidad | Propuesta, acordada o aplicada |

Para la limpieza, conservar el valor original y especificar cuándo se cambia, excluye o imputa. Para conversiones y métricas nuevas, registrar fórmula, unidad, referencia y casos en que queda indefinida. La etapa que aplique cada decisión deberá indicar las comprobaciones realizadas.
