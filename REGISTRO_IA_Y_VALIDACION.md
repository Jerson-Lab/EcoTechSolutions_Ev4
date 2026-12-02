# Registro crítico de decisiones asistidas por IA

El desarrollo recibió apoyo de ChatGPT y Claude, según el informe actualizado aportado por el autor. Las siguientes son contribuciones que pueden contrastarse con el código, **no** una transcripción íntegra de todas las interacciones de IA.

| Propuesta / contribución | Decisión y validación concreta |
| --- | --- |
| Diseñar tablas SQLite | Se adoptó con FK y UNIQUE; ver base_datos.py y TM. |
| CRUD y desactivación lógica | Se adoptó; validación de campos y pruebas CRUD en TM. |
| Relacionar empleados y proyectos | Se ajustó con INSERT SELECT y verificación de activos; TM. |
| Reutilizar APIs de ES3 | Se verificaron funciones y respuestas; mocks en TI. |
| Validar presupuestos con Decimal | Se adoptó por precisión decimal; TI y TM. |
| Hash PBKDF2 + salt | Se adoptó; comprobar salt/hash sin contraseña plana en TE. |
| Bloqueo persistente y escritura atómica | Se adoptó en seguridad.py; TS valida casos de bloqueo y reemplazo. |
| Roles diferenciados | Se adoptó solo en menús; TS comprueba permisos y se declara la brecha. |
| Abstracciones POO | Se adoptó mínimamente; TA cubre interfaces y polimorfismo. |
| Diagramas UML y BPMN | Se contrastaron con métodos y consultas existentes; fuentes editables incluidas. |
| Cronograma y sprints | Se conservó como reconstrucción; fechas reales extraídas de GitHub. |
| Cifrado de correo | Se descartó por dependencia, claves y migración; riesgo residual declarado. |
| Matriz de riesgos y trazabilidad | Se incorporó para justificar decisiones; requiere revisión del autor. |

Para defenderlo, el autor debe poder explicar cada decisión y demostrar las pruebas correspondientes. No se debe atribuir autoría ni procesos de revisión a integrantes o sesiones sin evidencia.
