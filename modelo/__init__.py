"""Paquete del modelo del juego de Torres de Hanói."""

from .disco import Disco
from .torre import Torre
from .juego import JuegoDeTorres

__all__ = ["Disco", "Torre", "JuegoDeTorres"]