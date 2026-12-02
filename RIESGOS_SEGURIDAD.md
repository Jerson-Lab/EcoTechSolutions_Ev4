# Análisis sistemático de seguridad de EcoTech Solutions

Evaluación cualitativa: amenaza → impacto → control aplicado → riesgo residual.
No equivale a un pentest, auditoría formal ni a cifrado de datos personales.

| Amenaza | Impacto | Control existente | Riesgo residual |
| --- | --- | --- | --- |
| Ataques a contraseñas | Alta | PBKDF2, salt aleatorio, bloqueo 3/5 min | Medio: sin MFA ni recuperación |
| Enumeración de cuentas | Media | Mensajes genéricos; hash de relleno | Medio: tiempos no idénticos en todos los flujos |
| Privilegios no autorizados | Alta | Roles admin/consulta en menús | Medio-alto: repositorios sin autorización propia |
| Cuenta antigua sin rol | Alta | Compatibilidad: admin implícito | Alto: revisar migración segura de cuentas |
| Datos personales en SQLite | Alta | Archivo local, .gitignore, validaciones | Medio-alto: correos sin cifrado en reposo |
| SQL malicioso / incoherencia | Alta | Parámetros SQL, FOREIGN KEY, CHECK, UNIQUE | Bajo-medio: depende del control físico del archivo |
| Archivo JSON incompleto | Media | Escritura atómica y reemplazo | Medio: simultaneidad entre procesos no resuelta |
| Fallo o dato erróneo de APIs | Media | HTTPS, timeout, validaciones, mocks | Medio: servicio externo o tasa desactualizada |

## Riesgo relevante para la defensa

- Las cuentas antiguas sin campo `rol` se tratan como administradoras por compatibilidad. Requiere migración segura.
- Las verificaciones de rol se aplican en menús, pero el repositorio no implementa permisos propios.
- La base SQLite conserva correos en texto claro. `.gitignore` evita publicarla accidentalmente, pero no cifra el disco.
- Cifrar SQLite queda como mejora futura por las exigencias de dependencias, migración de datos y custodia de claves.
- El tiempo de respuesta de todos los casos de autenticación no se ha medido con un experimento estadístico; la medida de hash de relleno reduce, pero no elimina, la enumeración.
