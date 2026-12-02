# EcoTech Solutions

Aplicación de consola en Python para gestionar **empleados, proyectos y asignaciones**, con persistencia en SQLite, acceso seguro con roles y consulta de servicios externos (clima y tipo de cambio).

Desarrollada para la asignatura **TI3021 Programación Orientada a Objeto Seguro** (Evaluación Sumativa 4). Continúa el proyecto EcoTech Solutions de evaluaciones anteriores, por autorización del docente.

## 1. Funcionalidades

| Módulo | Qué permite |
| --- | --- |
| Acceso | Registro e inicio de sesión con contraseñas protegidas (PBKDF2-HMAC-SHA256 + salt). |
| Roles | `admin` (gestiona todo) y `consulta` (solo lectura y consultas externas). |
| Empleados | Registrar, listar, modificar, desactivar y reactivar (borrado lógico). |
| Proyectos | Registrar, listar, modificar, desactivar y reactivar, con presupuesto, moneda y estado. |
| Asignaciones | Asignar empleados activos a proyectos activos, listar, consultar por proyecto y retirar. |
| Servicios externos | Clima de ciudades chilenas (Open-Meteo), tipo de cambio USD/EUR a CLP (ExchangeRate-API), y ambos aplicados a un proyecto. |
| Administración | El admin lista usuarios y cambia sus roles. |

## 2. Seguridad

- **Contraseñas:** PBKDF2-HMAC-SHA256, salt aleatorio de 16 bytes y 600.000 iteraciones; comparación con `secrets.compare_digest`.
- **Roles:** el primer usuario registrado es `admin`; los siguientes quedan como `consulta` hasta que un admin los cambie. Las cuentas anteriores a la existencia de roles (sin campo `rol`) se tratan como `admin`. Las acciones de escritura exigen rol `admin` en cada menú. El sistema no permite dejar de tener administradores.
- **Bloqueo persistente:** tras 3 contraseñas incorrectas la cuenta se bloquea 5 minutos. El estado se guarda en `usuarios.json`, por lo que reiniciar el programa no lo evita.
- **Sin enumeración de usuarios:** el mensaje de error es el mismo para usuario inexistente, clave incorrecta o cuenta bloqueada, y se calcula un PBKDF2 de relleno ante usuarios inexistentes; no se garantiza igualdad exacta de tiempos en todos los caminos. El registro tampoco confirma si un nombre ya existe.
- **Datos:** consultas SQL parametrizadas, `CHECK`, `UNIQUE` y claves foráneas en SQLite, validación de entradas y escritura atómica de `usuarios.json`.
- **Repositorio:** `.gitignore` excluye `usuarios.json`, `ecotech.db`, `__pycache__`, `.env` y registros.

## 3. Estructura

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Menú principal, panel privado y administración de usuarios. |
| `seguridad.py` | Registro, login, roles, bloqueo y persistencia de usuarios. |
| `validaciones.py` | Validación de usuario, contraseña y ciudad. |
| `base_datos.py` | Conexión y esquema SQLite. |
| `empleados.py`, `proyectos.py`, `asignaciones.py` | Entidades (dataclasses) y repositorios. |
| `menu_empleados.py`, `menu_proyectos.py`, `menu_asignaciones.py` | Menús de consola con control de permisos. |
| `clima.py`, `monedas.py`, `servicios_proyectos.py`, `errores_api.py` | Consumo de APIs y manejo de errores. |
| `test_*.py` | Pruebas automáticas (`unittest`): cinco archivos, 71 pruebas. |
| `abstracciones.py` | ABC compartidas, herencia y `cantidad_activos()` polimórfico. |
| `RIESGOS_SEGURIDAD.md` | Matriz amenaza–control–riesgo residual. |
| `REGISTRO_IA_Y_VALIDACION.md` | Registro ampliado de decisiones de IA. |
| `HISTORIAL_COMMITS.md` | Fechas y mensajes comprobados del historial anterior. |
| `TRAZABILIDAD.md` | Requerimientos → módulos → pruebas. |
| `ANALISIS_SEGURIDAD_IA.md` | Seguridad y uso crítico de IA. |

## 4. Ejecución

Requiere Python 3.10 o superior (se usa `int | None`) y conexión a Internet solo para las consultas externas. No necesita instalar paquetes.

```
py main.py
```

La base `ecotech.db` se crea sola al entrar a los menús de gestión. El primer usuario que se registre será administrador.

## 5. Pruebas

```
py -m unittest discover -v
```

Son 71 pruebas: 20 de seguridad y APIs (`test_ecotech.py`), 16 de módulos y base de datos (`test_modulos_es4.py`), 11 de integración con APIs simuladas (`test_integracion_es4.py`) 20 de roles, bloqueo y validaciones (`test_mejoras_es4.py`) y 4 de interfaces abstractas y polimorfismo (`test_abstracciones_es4.py`). Las pruebas con base de datos o usuarios usan carpetas temporales y no tocan los datos reales.

## 6. Limitaciones

- Es un prototipo académico de consola.
- La base SQLite no está cifrada.
- Los tipos de cambio son referenciales.
- El clima y el tipo de cambio dependen de la disponibilidad de los servicios externos.
- Los roles se asignan por usuario y no hay recuperación de contraseña.

## 7. POO y refactor de bajo riesgo

`Empleado` y `Proyecto` implementan la interfaz `EntidadValidable` (ABC y método abstracto `validar`).
Los tres repositorios heredan de `RepositorioConsultable`, cada uno implementa `listar()` y hereda `cantidad_activos()`.
La misma operación resuelve resultados diferentes mediante polimorfismo. Se conservaron los CRUD y se agregaron pruebas automáticas.

## 8. Material para evaluación

El ZIP incluye el informe Word, matrices ampliadas, imágenes y fuentes editables BPMN 2.0 con carriles.
El software mejorado dentro de este ZIP **puede ser más reciente que GitHub**, por lo que es necesario sincronizarlo antes de entregar el enlace del repositorio.

La guía original de ES4 describe «Viajes Aventura». Este paquete documenta EcoTech Solutions bajo la continuidad autorizada por el docente; conviene conservar constancia de esa autorización.
