import json
import os
import hashlib
import secrets
import getpass
import time

from pathlib import Path
from validaciones import validar_usuario, validar_contrasena

RUTA_USUARIOS = Path(__file__).with_name("usuarios.json")
ITERACIONES = 600_000

ROL_ADMIN = "admin"
ROL_CONSULTA = "consulta"
ROLES_VALIDOS = (ROL_ADMIN, ROL_CONSULTA)

# Bloqueo persistente: se guarda en usuarios.json, por lo que
# sobrevive a cerrar y volver a abrir el programa.
MAX_FALLOS = 3
BLOQUEO_SEGUNDOS = 300

MENSAJE_FALLO = "Usuario o contraseña incorrectos."

# Hash de relleno para que verificar un usuario inexistente tarde
# lo mismo que verificar uno real (evita deducir usuarios por tiempo).
_SALT_RELLENO = secrets.token_bytes(16)


def cargar_usuarios():
    if not RUTA_USUARIOS.exists():
        return {}

    try:
        with open(RUTA_USUARIOS, "r", encoding="utf-8") as archivo:
            usuarios = json.load(archivo)

        if not isinstance(usuarios, dict):
            print("Error: formato de usuarios incorrecto.")
            return None

        return usuarios

    except (OSError, json.JSONDecodeError, UnicodeError):
        print("Error al cargar los usuarios registrados.")
        return None


def guardar_usuarios(usuarios):
    """Escritura atómica: evita dejar el JSON a medias si el
    programa se interrumpe mientras guarda."""
    temporal = RUTA_USUARIOS.with_name(RUTA_USUARIOS.name + ".tmp")

    with open(temporal, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4)

    os.replace(temporal, RUTA_USUARIOS)


def _calcular_hash(contrasena, salt, iteraciones=None):
    if iteraciones is None:
        iteraciones = ITERACIONES

    return hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        salt,
        iteraciones
    )


def rol_de(datos_usuario):
    """Las cuentas creadas antes de existir los roles no tienen el
    campo 'rol'; se consideran administradores (cuentas originales)."""
    rol = datos_usuario.get("rol", ROL_ADMIN)

    if rol not in ROLES_VALIDOS:
        return ROL_CONSULTA

    return rol


def obtener_rol(usuario):
    usuarios = cargar_usuarios()

    if not usuarios or usuario not in usuarios:
        return ROL_CONSULTA

    return rol_de(usuarios[usuario])


def exigir_admin(rol):
    if rol != ROL_ADMIN:
        raise PermissionError(
            "Acceso denegado: esta acción requiere rol administrador."
        )


def registrar_usuario():
    print("\n=== REGISTRO DE USUARIOS ===")

    usuario = input("Ingrese un nombre de usuario: ").strip()

    if not validar_usuario(usuario):
        print("Usuario inválido. Use entre 3 y 20 caracteres.")
        return

    usuarios = cargar_usuarios()
    if usuarios is None:
        return

    if usuario in usuarios:
        print("No fue posible registrar ese nombre de usuario.")
        return

    contrasena = getpass.getpass("Ingrese una contraseña: ")

    if not validar_contrasena(contrasena):
        print("La contraseña debe tener al menos 10 caracteres,")
        print("una letra y un numero, y no superar 128 caracteres.")
        return

    confirmar = getpass.getpass("Confirme su contraseña: ")

    if contrasena != confirmar:
        print("Las contraseñas no coinciden.")
        return

    salt = secrets.token_bytes(16)

    # El primer usuario del sistema es administrador. Los registros
    # posteriores quedan como "consulta" hasta que un admin los cambie.
    rol = ROL_ADMIN if not usuarios else ROL_CONSULTA

    usuarios[usuario] = {
        "salt": salt.hex(),
        "hash": _calcular_hash(contrasena, salt).hex(),
        "iteraciones": ITERACIONES,
        "rol": rol
    }

    guardar_usuarios(usuarios)

    print(f"Usuario registrado correctamente con rol '{rol}'.")


def iniciar_sesion():
    print("\n=== INICIO DE SESIÓN ===")

    usuarios = cargar_usuarios()
    if usuarios is None:
        return None

    for intento in range(1, MAX_FALLOS + 1):
        usuario = input("Nombre de usuario: ").strip()
        contrasena = getpass.getpass("Contraseña: ")

        datos = None
        if validar_usuario(usuario):
            datos = usuarios.get(usuario)

        if datos is None:
            # Mismo costo de tiempo que un usuario real.
            _calcular_hash(contrasena, _SALT_RELLENO)
            print(MENSAJE_FALLO)
            print(f"Intento {intento} de {MAX_FALLOS}")
            continue

        try:
            salt = bytes.fromhex(datos["salt"])
            hash_guardado = bytes.fromhex(datos["hash"])
            iteraciones = datos["iteraciones"]

            if not isinstance(iteraciones, int):
                raise ValueError("Iteraciones inválidas")

            if not 100_000 <= iteraciones <= 2_000_000:
                raise ValueError("Iteraciones fuera de rango")

            hash_ingresado = _calcular_hash(contrasena, salt, iteraciones)

            coincide = secrets.compare_digest(
                hash_ingresado,
                hash_guardado
            )

        except (KeyError, ValueError, TypeError):
            print("Error en los datos de autenticación")
            return None

        ahora = time.time()
        bloqueado_hasta = datos.get("bloqueado_hasta", 0)

        if not isinstance(bloqueado_hasta, (int, float)):
            bloqueado_hasta = 0

        if bloqueado_hasta > ahora:
            # Aunque la clave sea correcta, no se permite el acceso.
            # El mensaje es el mismo para no revelar que la cuenta existe.
            print(MENSAJE_FALLO)
            print("Si el problema persiste, espere unos minutos.")
            continue

        if coincide:
            if datos.get("fallos") or datos.get("bloqueado_hasta"):
                datos["fallos"] = 0
                datos.pop("bloqueado_hasta", None)
                guardar_usuarios(usuarios)

            print("\nInicio de sesión exitoso.")
            print(f"Bienvenido, {usuario}")
            return usuario

        fallos = datos.get("fallos", 0)
        fallos = fallos + 1 if isinstance(fallos, int) else 1
        datos["fallos"] = fallos

        if fallos >= MAX_FALLOS:
            datos["bloqueado_hasta"] = ahora + BLOQUEO_SEGUNDOS
            datos["fallos"] = 0

        guardar_usuarios(usuarios)

        print(MENSAJE_FALLO)
        print(f"Intento {intento} de {MAX_FALLOS}")

    print("\nSe alcanzó el máximo de intentos.")
    return None


def listar_usuarios():
    usuarios = cargar_usuarios()

    if not usuarios:
        return []

    return sorted(
        (nombre, rol_de(datos)) for nombre, datos in usuarios.items()
    )


def cambiar_rol(usuario, nuevo_rol):
    if nuevo_rol not in ROLES_VALIDOS:
        raise ValueError("Rol no permitido.")

    usuarios = cargar_usuarios()

    if usuarios is None or usuario not in usuarios:
        raise ValueError("El usuario no existe.")

    if rol_de(usuarios[usuario]) == ROL_ADMIN and nuevo_rol != ROL_ADMIN:
        admins = [
            u for u, d in usuarios.items() if rol_de(d) == ROL_ADMIN
        ]

        if len(admins) <= 1:
            raise ValueError(
                "No se puede quitar el rol al único administrador."
            )

    usuarios[usuario]["rol"] = nuevo_rol
    guardar_usuarios(usuarios)
