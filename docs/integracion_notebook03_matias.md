# Integración de la revisión de Notebook 03

La entrega de Matías amplía P8 y P10, incluye figuras facetadas y añade una sección de validación. Esta rama integra su notebook sin modificar el original recibido, los datos C2C ni el trabajo compartido. Los criterios operativos siguen pendientes de ratificación; la integración técnica no implica aprobación metodológica.

## Diferencias frente a la versión anterior

- El notebook pasa de 23 celdas (12 de código) a 30 (16 de código): preparación del entorno; ampliación P8 con seis usos, análisis por ID y gráficos facetados; validación de consistencia; ampliación P10 con trayectorias, perfiles y tres figuras. La celda de salida final escribe 13 secciones.
- La preparación ahora acepta `C2C_DIR` y `REPORTS_DIR` tanto localmente como en Colab; no extrae ZIP ni depende de `/content`. Si no hay configuración, busca `data/processed/c2c_final` y, en Colab, el paquete extraído habitual. Las salidas locales van por defecto a `reports/c3_revisado`, no al informe original.
- Dependencias: pandas, numpy, matplotlib, scipy y Jupyter. El SQLite y el manifiesto deben proceder de la misma ejecución C2C; el notebook verifica sus hashes.

## Community Area: ajuste y alcance

P6 y la composición por área del grupo A de P9 usan la columna derivada `Community Area (normalizada)`: la etiqueta declarada se agrupa tras quitar espacios al inicio y final y convertir mayúsculas. `Community Area` original y las ausencias se conservan. No se unifican sinónimos, no se corrigen coordenadas y una etiqueta reconocible no valida la ubicación. El criterio de agrupación es provisional y requiere ratificación.

En el universo de 28.329 filas hay 28.021 etiquetas observadas: 157 literales frente a 80 tras esa transformación. En el escenario de P6 que además exige EUI observada, 21.530 filas producen 6.513 grupos literales o 6.029 normalizados. En P9, el grupo A totaliza 7.852 filas; los tres primeros recuentos de áreas, acumulados entre años, cambian de 1.658/1.646/606 a 2.000/1.892/764 para NEAR NORTH SIDE, LOOP y NEAR WEST SIDE. El cambio es de agrupación, no de candidatos ni de GEI. No se infiere una reasignación geográfica.

## Validación y pendientes

- El notebook integrado se ejecutó en kernel limpio con SQLite C2C y produjo 16 figuras y 13 secciones en una carpeta temporal, sin guardar outputs en el notebook.
- `tests/test_c3_revision_matias.py` comprueba la preservación de etiquetas originales/ausentes y las clases de trayectoria P10, incluidos años incompletos. No sustituye una batería científica completa para P1, P3, P5, P8 y P9.
- Deben ratificarse los umbrales y criterios de P1/P8, la agrupación textual P6/P9 y las definiciones y grupo de contraste P10. Las comparaciones siguen siendo descriptivas y no prueban causalidad.
- La procedencia y restricciones del conjunto original y las limitaciones geográficas de 2023 se mantienen. El PR #4 y las métricas de Luis son independientes: no se incorporan a este notebook ni al SQLite C2C.
- La revisión humana, la integración de C2C en GitHub y la reconciliación de la base de este trabajo con `main` son pasos posteriores; no se realizó push ni merge.
