"""Clase Disco: representa cada pieza del juego de Torres de Hanói."""


class Disco:
    """Encapsula los datos de una pieza y su comparación por tamaño."""

    def __init__(self, tamano):
        """Inicializa un disco con un tamaño dado.

        Args:
            tamano (int): Tamaño del disco, debe ser mayor que 0.

        Raises:
            ValueError: Si tamano no es un entero positivo.
        """
        if not isinstance(tamano, int) or tamano <= 0:
            raise ValueError("El tamaño del disco debe ser un entero positivo.")
        self._tamano = tamano

    @property
    def tamano(self):
        """Devuelve el tamaño del disco (solo lectura)."""
        return self._tamano

    def es_mayor_que(self, otro):
        """Devuelve True si este disco es más grande que 'otro'."""
        return self._tamano > otro.tamano

    def es_menor_que(self, otro):
        """Devuelve True si este disco es más pequeño que 'otro'."""
        return self._tamano < otro.tamano

    def __str__(self):
        """Representación textual del disco para dibujarlo."""
        return f"[{'=' * self._tamano}]"