# Trazabilidad: requerimientos → implementación → pruebas

| Requerimiento | Implementación | Pruebas |
| --- | --- | --- |
| RF-01 Registrar usuarios | `seguridad.registrar_usuario`, `validaciones.py` | `test_ecotech.py`, `test_mejoras_es4.py` |
| RF-02 Iniciar y cerrar sesión | `seguridad.iniciar_sesion`, `main.menu_privado` | `test_ecotech.py` |
| RF-03/04/05 Empleados (alta, listado, modificación, baja y reactivación lógicas) | `empleados.py`, `menu_empleados.py` | `test_modulos_es4.py` |
| RF-06/07 Proyectos (CRUD lógico) | `proyectos.py`, `menu_proyectos.py` | `test_modulos_es4.py` |
| RF-08/09/14 Asignaciones sin duplicados | `asignaciones.py`, `menu_asignaciones.py`, `UNIQUE` en `base_datos.py` | `test_modulos_es4.py` |
| RF-10/11 Clima y tipo de cambio | `clima.py`, `monedas.py` | `test_ecotech.py` |
| RF-12/13 Clima y conversión de un proyecto | `servicios_proyectos.py` | `test_integracion_es4.py` |
| **RF-15** Roles `admin` / `consulta` | `seguridad.rol_de`, `exigir_admin`, menús | `test_mejoras_es4.py` |
| **RF-16** Administración de roles de usuarios | `main.administrar_usuarios`, `seguridad.cambiar_rol` | `test_mejoras_es4.py` |
| RNF-01 Hash con salt | `seguridad._calcular_hash` | `test_ecotech.py` |
| RNF-02 Acceso solo autenticado | `main.main` | `test_ecotech.py` |
| RNF-03 Validación de datos | `validaciones.py`, métodos `validar()` | `test_ecotech.py`, `test_modulos_es4.py`, `test_mejoras_es4.py` |
| RNF-04 SQL parametrizado | Repositorios | `test_modulos_es4.py` |
| RNF-05/06 Persistencia e integridad | `base_datos.py` | `test_modulos_es4.py` |
| RNF-07 Errores de APIs | `errores_api.py`, `clima.py`, `monedas.py` | `test_ecotech.py`, `test_integracion_es4.py` |
| RNF-10 Datos privados fuera de Git | `.gitignore` | Revisión manual (`git ls-files`) |
| **RNF-11** Bloqueo persistente de cuenta | `seguridad.iniciar_sesion` | `test_mejoras_es4.py` |
| **RNF-12** Sin enumeración de usuarios | `seguridad.iniciar_sesion`, `registrar_usuario` | `test_mejoras_es4.py` |
| **RNF-13** Escritura atómica de usuarios | `seguridad.guardar_usuarios` | `test_mejoras_es4.py` |

En negrita están los requerimientos agregados en esta versión.
