import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import base_datos
from abstracciones import EntidadValidable, RepositorioConsultable
from empleados import Empleado, RepositorioEmpleados
from proyectos import Proyecto, RepositorioProyectos
from asignaciones import RepositorioAsignaciones


class TestAbstraccionesES4(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.parche = patch.object(base_datos, "RUTA_BD", Path(self.tmp.name) / "prueba.db")
        self.parche.start()
        self.addCleanup(self.parche.stop)
        base_datos.inicializar_base_datos()

    def test_01_no_instanciar_interfaz_de_entidad(self):
        with self.assertRaises(TypeError):
            EntidadValidable()

    def test_02_no_instanciar_repositorio_abstracto(self):
        with self.assertRaises(TypeError):
            RepositorioConsultable()

    def test_03_herencia_y_validacion(self):
        e = Empleado("Ana Rojas", "Analista", "ANA@EJEMPLO.CL")
        p = Proyecto("Proyecto Solar", "", "Chillán", "2026-12-01", "2027-01-31", 500, "clp")
        self.assertIsInstance(e, EntidadValidable)
        self.assertIsInstance(p, EntidadValidable)
        e.validar()
        p.validar()
        self.assertEqual(e.correo, "ana@ejemplo.cl")
        self.assertEqual(p.moneda, "CLP")

    def test_04_polimorfismo_y_conteo_de_repositorios(self):
        empleados = RepositorioEmpleados()
        proyectos = RepositorioProyectos()
        asignaciones = RepositorioAsignaciones()

        empleado_id = empleados.registrar(Empleado("Ana Rojas", "Analista", "ana@ejemplo.cl"))
        proyecto_id = proyectos.registrar(Proyecto("Proyecto Solar", "", "Chillán", "2026-12-01", "2027-01-31", 500, "CLP"))
        asignaciones.asignar(empleado_id, proyecto_id)

        repositorios = [empleados, proyectos, asignaciones]
        self.assertTrue(all(isinstance(r, RepositorioConsultable) for r in repositorios))
        self.assertEqual([r.cantidad_activos() for r in repositorios], [1, 1, 1])


if __name__ == "__main__":
    unittest.main()
