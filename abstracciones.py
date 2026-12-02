"""Interfaces abstractas compartidas de EcoTech Solutions.

Las clases de dominio validan sus propios datos. Los repositorios
implementan un contrato de listado y comparten una operacion de conteo.
"""
from abc import ABC, abstractmethod


class EntidadValidable(ABC):
    @abstractmethod
    def validar(self):
        """Comprobar y normalizar los datos de la entidad."""
        raise NotImplementedError


class RepositorioConsultable(ABC):
    @abstractmethod
    def listar(self):
        """Devolver registros activos o asignaciones visibles."""
        raise NotImplementedError

    def cantidad_activos(self):
        """Ejemplo de polimorfismo: usa listar() del repositorio concreto."""
        return len(self.listar())
