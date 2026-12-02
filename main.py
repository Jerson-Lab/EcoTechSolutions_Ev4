from seguridad import (
    registrar_usuario,
    iniciar_sesion,
    obtener_rol,
    listar_usuarios,
    cambiar_rol,
    exigir_admin,
    ROLES_VALIDOS
)
from clima import consultar_clima
from monedas import consultar_tipo_cambio
from menu_empleados import menu_empleados
from menu_proyectos import menu_proyectos
from menu_asignaciones import menu_asignaciones
from servicios_proyectos import (
    consultar_clima_proyecto,
    convertir_presupuesto_proyecto
)

def mostrar_menu():
    print("\n=== ECOTECH SOLUTIONS ===")
    print("1. Registrar usuario")
    print("2. Iniciar sesión")
    print("3. Salir")


def administrar_usuarios(rol):
    exigir_admin(rol)

    print("\n=== ADMINISTRACIÓN DE USUARIOS ===")

    for nombre, rol_usuario in listar_usuarios():
        print(f"- {nombre} ({rol_usuario})")

    objetivo = input("\nUsuario a modificar (Enter para volver): ").strip()

    if not objetivo:
        return

    nuevo_rol = input(
        f"Nuevo rol ({' / '.join(ROLES_VALIDOS)}): "
    ).strip().lower()

    cambiar_rol(objetivo, nuevo_rol)
    print("Rol actualizado correctamente.")


def menu_privado(usuario):
    rol = obtener_rol(usuario)

    while True:
        print("\n=== PANEL ECOTECH SOLUTIONS ===")
        print(f"Usuario conectado: {usuario} (rol: {rol})")

        print("\n1. Consultar clima")
        print("2. Consultar tipo de cambio")
        print("3. Gestión de empleados")
        print("4. Gestión de proyectos")
        print("5. Asignaciones de empleados")
        print("6. Administrar usuarios (solo admin)")
        print("7. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            consultar_clima()

        elif opcion == "2":
            consultar_tipo_cambio()

        elif opcion == "3":
            menu_empleados(rol)

        elif opcion == "4":
            menu_proyectos(rol)

        elif opcion == "5":
            menu_asignaciones(rol)

        elif opcion == "6":
            try:
                administrar_usuarios(rol)
            except PermissionError as error:
                print(error)
            except ValueError as error:
                print(f"Datos inválidos: {error}")

        elif opcion == "7":
            print("Sesión cerrada correctamente.")
            break


        else:
            print("Opción no válida.")

        
def main():
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_usuario()

        elif opcion == "2":
            usuario = iniciar_sesion()

            if usuario is not None:
                menu_privado(usuario)

        elif opcion == "3":
            print("Saliendo del sistema...")
            break

        else:
            print("Opcion no valida. Intente nuevamente")

if __name__ == "__main__":
    main()