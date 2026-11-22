# Integraci?n de la revisi?n de Notebook 03

La entrega de Mat?as ampl?a P8 y P10, incluye figuras facetadas y a?ade una secci?n de validaci?n. Esta rama integra su notebook sin modificar el original recibido, los datos C2C ni el trabajo compartido. Los criterios operativos siguen pendientes de ratificaci?n; la integraci?n t?cnica no implica aprobaci?n metodol?gica.

## Diferencias frente a la versi?n anterior

- El notebook pasa de 23 celdas (12 de c?digo) a 30 (16 de c?digo): preparaci?n del entorno; ampliaci?n P8 con seis usos, an?lisis por ID y gr?ficos facetados; validaci?n de consistencia; ampliaci?n P10 con trayectorias, perfiles y tres figuras. La celda de salida final escribe 13 secciones.
- La preparaci?n ahora acepta `C2C_DIR` y `REPORTS_DIR` tanto localmente como en Colab; no extrae ZIP ni depende de `/content`. Si no hay configuraci?n, busca `data/processed/c2c_final` y, en Colab, el paquete extra?do habitual. Las salidas locales van por defecto a `reports/c3_revisado`, no al informe original.
- Dependencias: pandas, numpy, matplotlib, scipy y Jupyter. El SQLite y el manifiesto deben proceder de la misma ejecuci?n C2C; el notebook verifica sus hashes.

## Community Area: ajuste y alcance

P6 y la composici?n por ?rea del grupo A de P9 usan la columna derivada `Community Area (normalizada)`: la etiqueta declarada se agrupa tras quitar espacios al inicio y final y convertir may?sculas. `Community Area` original y las ausencias se conservan. No se unifican sin?nimos, no se corrigen coordenadas y una etiqueta reconocible no valida la ubicaci?n. El criterio de agrupaci?n es provisional y requiere ratificaci?n.

En el universo de 28.329 filas hay 28.021 etiquetas observadas: 157 literales frente a 80 tras esa transformaci?n. En el escenario de P6 que adem?s exige EUI observada, 21.530 filas producen 6.513 grupos literales o 6.029 normalizados. En P9, el grupo A totaliza 7.852 filas; los tres primeros recuentos de ?reas, acumulados entre a?os, cambian de 1.658/1.646/606 a 2.000/1.892/764 para NEAR NORTH SIDE, LOOP y NEAR WEST SIDE. El cambio es de agrupaci?n, no de candidatos ni de GEI. No se infiere una reasignaci?n geogr?fica.

## Validaci?n y pendientes

- El notebook integrado se ejecut? en kernel limpio con SQLite C2C y produjo 16 figuras y 13 secciones en una carpeta temporal, sin guardar outputs en el notebook.
- `tests/test_c3_revision_matias.py` comprueba la preservaci?n de etiquetas originales/ausentes y las clases de trayectoria P10, incluidos a?os incompletos. No sustituye una bater?a cient?fica completa para P1, P3, P5, P8 y P9.
- Deben ratificarse los umbrales y criterios de P1/P8, la agrupaci?n textual P6/P9 y las definiciones y grupo de contraste P10. Las comparaciones siguen siendo descriptivas y no prueban causalidad.
- La procedencia y restricciones del conjunto original y las limitaciones geogr?ficas de 2023 se mantienen. El PR #4 y las m?tricas de Luis son independientes: no se incorporan a este notebook ni al SQLite C2C.
- La revisi?n humana, la integraci?n de C2C en GitHub y la reconciliaci?n de la base de este trabajo con `main` son pasos posteriores; no se realiz? push ni merge.
