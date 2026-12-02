# Trazabilidad ampliada — EcoTech Solutions ES4

La matriz referencia el código y los modelos de la versión que acompaña este ZIP.
Los identificadores UC son claves de correspondencia con las funciones dibujadas en el diagrama conceptual de casos de uso.

Abreviaturas: TE=`test_ecotech.py`; TM=`test_modulos_es4.py`; TI=`test_integracion_es4.py`; TS=`test_mejoras_es4.py`; TA=`test_abstracciones_es4.py`.

## RF → casos de uso → UML/BPMN → código → pruebas

| RF | Caso de uso (UC) | Clase / BPMN | Implementación | Pruebas |
| --- | --- | --- | --- | --- |
| RF-01 | UC-01 Registro | Seguridad / BPMN login | seguridad.py | TE, TS |
| RF-02 | UC-02 Sesión | BPMN inicio sesión | seguridad.py; main.py | TE, TS |
| RF-03 | UC-03 Alta empleado | Empleado / RepositorioEmpleados | empleados.py; menú | TM |
| RF-04 | UC-04 Ver/editar empleado | Empleado / RepositorioEmpleados | empleados.py; menú | TM |
| RF-05 | UC-05 Estado empleado | Empleado / RepositorioEmpleados | empleados.py; menú | TM |
| RF-06 | UC-06 Alta proyecto | Proyecto / RepositorioProyectos | proyectos.py; menú | TM |
| RF-07 | UC-07 Gestionar proyecto | Proyecto / RepositorioProyectos | proyectos.py; menú | TM |
| RF-08 | UC-08 Asignar empleado | Asignacion / BPMN asignación | asignaciones.py; menú | TM |
| RF-09 | UC-09 Ver/quitar asignación | Asignacion / RepositorioAsignaciones | asignaciones.py; menú | TM |
| RF-10 | UC-10 Clima ciudad | Servicio Open-Meteo | clima.py | TE |
| RF-11 | UC-11 Tipo de cambio | Servicio ExchangeRate-API | monedas.py | TE |
| RF-12 | UC-12 Clima proyecto | Proyecto / servicio API | servicios_proyectos.py | TI |
| RF-13 | UC-13 Presupuesto CLP | Proyecto / servicio API | servicios_proyectos.py | TI |
| RF-14 | UC-08 Sin duplicados | Asignacion / BPMN asignación | base_datos.py; asignaciones.py | TM |
| RF-15 | UC-14 Control de roles | Seguridad / BPMN autorización | seguridad.py; menús | TS |
| RF-16 | UC-15 Administrar roles | Seguridad / UC administración | seguridad.py; main.py | TS |

## RNF → propiedad → modelo → evidencia

| RNF | Propiedad | Modelo / componente | Evidencia técnica |
| --- | --- | --- | --- |
| RNF-01 | Hash y salt | Seguridad / BPMN login | seguridad.py; TE, TS |
| RNF-02 | Acceso y roles | Seguridad / casos de uso | main.py; menús; TS |
| RNF-03 | Validación de entradas | Empleado, Proyecto | validaciones.py; TE, TM, TS |
| RNF-04 | SQL parametrizado | Repositorios | empleados.py, proyectos.py, asignaciones.py; TM |
| RNF-05 | Persistencia local | SQLite / modelo relacional | base_datos.py; TM |
| RNF-06 | Integridad referencial | SQLite / relaciones N:M | base_datos.py; TM |
| RNF-07 | Tolerancia a fallos de API | Servicios externos | clima.py, monedas.py; TE, TI |
| RNF-08 | Mensajes en español | Interfaz de consola | main.py y menu_*.py; revisión manual |
| RNF-09 | Modularidad y pruebas | UML clases / interfaces ABC | abstracciones.py; TA |
| RNF-10 | Datos fuera de Git | .gitignore / seguridad | Revisión manual git ls-files |
| RNF-11 | Bloqueo persistente | BPMN inicio de sesión | seguridad.py; TS |
| RNF-12 | Reducción de enumeración | BPMN inicio de sesión | seguridad.py; TS; riesgo residual |
| RNF-13 | Escritura atómica JSON | Archivo usuarios.json | seguridad.py; TS |
