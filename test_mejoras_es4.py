import io
import json
import tempfile
import unittest

from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import seguridad
import menu_empleados
from empleados import Empleado
from proyectos import Proyecto


def silencio():
    return redirect_stdout(io.StringIO())


class PruebasRolesYBloqueo(unittest.TestCase):

    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = Path(self.carpeta.name) / "usuarios.json"

        self.parches = [
            patch.object(seguridad, "RUTA_USUARIOS", self.ruta),
            patch.object(seguridad, "ITERACIONES", 100_000),
        ]
        for parche in self.parches:
            parche.start()

    def tearDown(self):
        for parche in self.parches:
            parche.stop()
        self.carpeta.cleanup()

    def registrar(self, usuario, clave="ClaveSegura2026"):
        with patch("builtins.input", return_value=usuario), \
             patch("seguridad.getpass.getpass", side_effect=[clave, clave]), \
             silencio():
            seguridad.registrar_usuario()

    def intentar_login(self, usuario, claves):
        with patch("builtins.input", return_value=usuario), \
             patch("seguridad.getpass.getpass", side_effect=claves), \
             silencio():
            return seguridad.iniciar_sesion()

    def datos(self):
        return json.loads(self.ruta.read_text(encoding="utf-8"))

    def test_primer_usuario_es_admin_y_siguientes_consulta(self):
        self.registrar("jefe01")
        self.registrar("alumno01")

        datos = self.datos()
        self.assertEqual(datos["jefe01"]["rol"], "admin")
        self.assertEqual(datos["alumno01"]["rol"], "consulta")

    def test_cuenta_antigua_sin_rol_se_trata_como_admin(self):
        self.assertEqual(seguridad.rol_de({"salt": "00"}), "admin")

    def test_rol_desconocido_cae_a_consulta(self):
        self.assertEqual(seguridad.rol_de({"rol": "superhéroe"}), "consulta")

    def test_exigir_admin_rechaza_consulta(self):
        with self.assertRaises(PermissionError):
            seguridad.exigir_admin("consulta")

        seguridad.exigir_admin("admin")

    def test_no_se_puede_quitar_rol_al_unico_admin(self):
        self.registrar("jefe01")

        with self.assertRaises(ValueError):
            seguridad.cambiar_rol("jefe01", "consulta")

    def test_cambiar_rol_persiste(self):
        self.registrar("jefe01")
        self.registrar("alumno01")

        seguridad.cambiar_rol("alumno01", "admin")

        self.assertEqual(self.datos()["alumno01"]["rol"], "admin")

    def test_rol_invalido_es_rechazado(self):
        self.registrar("jefe01")

        with self.assertRaises(ValueError):
            seguridad.cambiar_rol("jefe01", "root")

    def test_bloqueo_persistente_tras_tres_fallos(self):
        self.registrar("jefe01")

        resultado = self.intentar_login(
            "jefe01", ["mala1", "mala2", "mala3"]
        )
        self.assertIsNone(resultado)
        self.assertIn("bloqueado_hasta", self.datos()["jefe01"])

        # Aunque ahora se escriba la clave correcta, sigue bloqueado,
        # incluso "reiniciando" el procedimiento de login.
        resultado = self.intentar_login(
            "jefe01", ["ClaveSegura2026"] * 3
        )
        self.assertIsNone(resultado)

    def test_bloqueo_expira(self):
        self.registrar("jefe01")
        self.intentar_login("jefe01", ["mala1", "mala2", "mala3"])

        datos = self.datos()
        datos["jefe01"]["bloqueado_hasta"] = 1
        self.ruta.write_text(json.dumps(datos), encoding="utf-8")

        resultado = self.intentar_login("jefe01", ["ClaveSegura2026"])

        self.assertEqual(resultado, "jefe01")
        self.assertNotIn("bloqueado_hasta", self.datos()["jefe01"])

    def test_login_exitoso_reinicia_contador(self):
        self.registrar("jefe01")

        self.intentar_login("jefe01", ["mala1", "ClaveSegura2026"])

        self.assertEqual(self.datos()["jefe01"]["fallos"], 0)

    def test_usuario_inexistente_da_mismo_mensaje(self):
        self.registrar("jefe01")

        salida = io.StringIO()
        with patch("builtins.input", return_value="fantasma"), \
             patch("seguridad.getpass.getpass", return_value="x"), \
             redirect_stdout(salida):
            seguridad.iniciar_sesion()

        self.assertIn("Usuario o contraseña incorrectos.", salida.getvalue())

    def test_registro_duplicado_no_revela_si_existe(self):
        self.registrar("jefe01")

        salida = io.StringIO()
        with patch("builtins.input", return_value="jefe01"), \
             redirect_stdout(salida):
            seguridad.registrar_usuario()

        self.assertNotIn("ya esta registrado", salida.getvalue())

    def test_escritura_atomica_no_deja_temporal(self):
        self.registrar("jefe01")

        self.assertFalse(
            self.ruta.with_name("usuarios.json.tmp").exists()
        )


class PruebasPermisosEnMenus(unittest.TestCase):

    def test_consulta_no_puede_registrar_empleados(self):
        with patch("menu_empleados.inicializar_base_datos"), \
             patch("menu_empleados.RepositorioEmpleados") as repo, \
             patch("builtins.input", side_effect=["1", "6"]), \
             silencio():
            menu_empleados.menu_empleados("consulta")

        repo.return_value.registrar.assert_not_called()

    def test_consulta_si_puede_listar_empleados(self):
        with patch("menu_empleados.inicializar_base_datos"), \
             patch("menu_empleados.RepositorioEmpleados") as repo, \
             patch("builtins.input", side_effect=["2", "6"]), \
             silencio():
            repo.return_value.listar.return_value = []
            menu_empleados.menu_empleados("consulta")

        repo.return_value.listar.assert_called_once()

    def test_rol_por_defecto_es_el_mas_restrictivo(self):
        with patch("menu_empleados.inicializar_base_datos"), \
             patch("menu_empleados.RepositorioEmpleados") as repo, \
             patch("builtins.input", side_effect=["4", "6"]), \
             silencio():
            menu_empleados.menu_empleados()

        repo.return_value.desactivar.assert_not_called()

    def test_admin_si_puede_desactivar(self):
        with patch("menu_empleados.inicializar_base_datos"), \
             patch("menu_empleados.RepositorioEmpleados") as repo, \
             patch("builtins.input", side_effect=["4", "7", "6"]), \
             silencio():
            repo.return_value.desactivar.return_value = True
            menu_empleados.menu_empleados("admin")

        repo.return_value.desactivar.assert_called_once_with(7)


class PruebasValidacionesMejoradas(unittest.TestCase):

    def test_nombre_con_guion_y_apostrofe_es_valido(self):
        for nombre in ("María-José Pérez", "Sean O'Brien"):
            Empleado(nombre, "Analista", "a@b.cl").validar()

    def test_nombre_con_numeros_sigue_invalido(self):
        with self.assertRaises(ValueError):
            Empleado("Ana123", "Analista", "a@b.cl").validar()

    def test_ciudad_de_proyecto_con_simbolos_es_invalida(self):
        proyecto = Proyecto(
            nombre="Proyecto X",
            descripcion="",
            ciudad="Santiago; DROP TABLE",
            fecha_inicio="2026-12-01",
            fecha_fin="2027-01-01",
            presupuesto_centavos=100,
            moneda="CLP",
        )

        with self.assertRaises(ValueError):
            proyecto.validar()


if __name__ == "__main__":
    unittest.main()
