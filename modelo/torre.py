"""Clase Torre: representa una varilla del juego de Torres de Hanói.

Utiliza una estructura de pila (stack) para gestionar los discos.
"""

from .disco import Disco


class Torre:
    """Gestiona la pila de discos y la regla interna de apilado."""

    def __init__(self, nombre):
        """Inicializa una torre vacía con un nombre.

        Args:
            nombre (str): Identificador de la torre (ej. 'A', 'B', 'C').
        """
        self._nombre = nombre
        # Estructura de pila: el último elemento de la lista es el tope.
        self._discos = []

    @property
    def nombre(self):
        """Devuelve el nombre de la torre (solo lectura)."""
        return self._nombre

    def esta_vacia(self):
        """Devuelve True si la torre no tiene discos."""
        return len(self._discos) == 0

    def ver_tope(self):
        """Devuelve el disco superior sin extraerlo.

        Returns:
            Disco: El disco en el tope de la pila, o None si está vacía.
        """
        if self.esta_vacia():
            return None
        return self._discos[-1]

    def apilar(self, disco):
        """Coloca un disco en el tope de la pila validando la regla.

        Regla: nunca se puede colocar un disco mayor sobre uno menor.

        Args:
            disco (Disco): El disco a apilar.

        Raises:
            ValueError: Si se intenta apilar un disco mayor sobre uno menor.
        """
        tope = self.ver_tope()
        if tope is not None and disco.es_mayor_que(tope):
            raise ValueError(
                f"No se puede colocar un disco mayor sobre uno menor "
                f"en la torre {self._nombre}."
            )
        # Operación push de la pila.
        self._discos.append(disco)

    def retirar(self):
        """Extrae y devuelve el disco del tope de la pila.

        Returns:
            Disco: El disco retirado.

        Raises:
            IndexError: Si la torre está vacía.
        """
        if self.esta_vacia():
            raise IndexError(f"No se puede retirar de la torre vacía {self._nombre}.")
        # Operación pop de la pila.
        return self._discos.pop()

    def cantidad_discos(self):
        """Devuelve cuántos discos tiene la torre."""
        return len(self._discos)

    def __iter__(self):
        """Itera los discos desde el fondo hasta el tope de la pila."""
        return iter(self._discos)

    def __str__(self):
        """Representación textual de la torre con sus discos."""
        if self.esta_vacia():
            return f"Torre {self._nombre}: (vacía)"
        discos = " -> ".join(str(d) for d in self._discos)
        return f"Torre {self._nombre}: {discos}"