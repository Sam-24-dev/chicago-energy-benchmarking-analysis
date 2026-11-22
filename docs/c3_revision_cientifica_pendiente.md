# C3: decisiones pendientes y criterios para entrega

Las siguientes definiciones son operativas, NO aprobaciones del grupo. Su ratificacion corresponde al equipo. La ejecucion no demuestra causalidad ni valida geograficamente direcciones.

| Decision pendiente | Definicion actual | Justificacion y alternativas | Efecto y aprobacion |
|---|---|---|---|
| P8: cohortes y umbrales | Corte constructivo <=1950, 1951-1980, 1981-2000, >2000; superficie <=50k, 50-100k, 100-200k, >200k pies2. Estrato interpretable con >=20 filas y >=10 ID. Se muestran seis usos mas frecuentes; peor si ambas medianas son >=110% de la mediana de su uso. | Da contexto por uso y evita confundir 20 filas con 20 edificios. Alternativas: cohortes basadas en literatura, distintos soportes o comparacion continua sin ranking. | Cambia estratos, cobertura, resultados y poblaciones minoritarias; no existe umbral optimo demostrado. Requiere aprobacion. Year Built puede reflejar renovacion; campus y edificios multiples requieren cautela. |
| P10: trayectoria y contraste | Seis anos validos 2018-2023: mejora sostenida si nunca disminuye y termina mayor; deterioro inverso, estable si todos son iguales, mixta resto. Comparacion de perfil frente a no mejorados con valor inicial <=3.5. | Diferencia cambios de extremos de continuidad y reduce efecto techo; alternativas: exigir mejora estricta cada ano, permitir retrocesos, otros grupos de contraste y ajustar por estrella inicial. | Cambia grupos y conclusiones; diferencias descriptivas no prueban causalidad. Sin seis anos validos no se clasifica trayectoria. Requiere aprobacion. |
| P6/P9: nombres de areas | Variable derivada trim + mayusculas, manteniendo Community Area literal y ausencias; no geocodificacion. | Une diferencias mecanicas de texto; alternativas: etiquetas literales o un catalogo validado por humanos. | P6: 6513 a 6029 grupos en la misma muestra; P9: cambia recuento por etiqueta sin cambiar emisiones ni grupo ABC. No certifica ubicacion, especialmente en 2023. Requiere aprobacion. |

## Dependencias y orden de integracion

PR #11 f580be8 es ancestro local del trabajo C2C 46dd182, seguido por Notebook03 f22d450 y commits de revision C3 52580bf, 9d97753 y a085089. Una integracion squash modifica identidad Git de commits: verificar contenido real y resolver la base, no comparar solo ancestros SHA. Orden propuesto: revision cruzada y decision autorizada sobre PR #11; integrar C2C con sus pruebas y contrato de datos en rama basada en main actualizado; despues trasladar el diff exclusivamente C3 contra C2C integrado, revisando dependencias y sin duplicar los archivos previos. No se ejecutan operaciones remotas en esta etapa. PR #4 es independiente.

## Plan editorial posterior: cuatro notebooks

- Explicar objetivos y metodologias con lenguaje academico claro; sustituir titulos cripticos y explicar abreviaturas y variables derivadas.
- Introducir cada analisis antes del codigo, interpretar resultados y graficos y mantener nombres, unidades y ejes legibles.
- Documentar limitaciones y referencias; retirar unicamente depuracion, comentarios temporales y referencias internas impropias para la entrega.
- Preservar calculos, evidencias y trazabilidad; nunca atribuir al equipo decisiones, validaciones o resultados no realizados.
- Este listado no autoriza reescribir notebooks en esta fase.

## Evidencia de ejecucion reproducible

- Kernel Jupyter limpio, Python 3.14, Notebook 03 SHA-256 `26a7180c4dd51615a899c89d026dd78cc44004f6c4ac18d8929525562164ecdf`: 16 celdas de codigo sin excepciones; 16 figuras y 13 secciones. SQLite C2C SHA-256 antes y despues `38bd5ec05027ba8b92bd601765070f453fe51c94c2bef603de76befab8ad030a`; el notebook comprueba manifiesto y claves.
- Informe SHA-256 `0a6ce4008c7640a97b9dbd49ba748de545c6e05db13e3402165a9bc9c4735aa5`, identico al de la ejecucion anterior; P1 22692 candidatos y 536 alertas; P3 18595 y Spearman score/EUI -0.676; P6 6029 grupos; P8 21703; P9 21714; P10 2133 extremos y 1398 series completas. Son resultados operativos, no aprobaciones.
- Pruebas sinteticas `python -m unittest discover -s tests -p "test_c3*.py" -v`: P1 IQR y soporte 20, P3 Spearman con empates, P5 pares y denominador cero, P8 limites de cohortes/superficie, P9 corte ABC y total cero, y dos pruebas existentes de P10/etiquetas. Las pruebas cubren casos seleccionados, no garantizan toda la validez cientifica ni reemplazan revision humana.
- Evidencia de ejecucion local temporal: carpeta `icd_c3_science_yacgthww` en el directorio temporal del usuario; no se incorporan los datos procesados ni resultados en Git. No se ejecuto en Colab.
