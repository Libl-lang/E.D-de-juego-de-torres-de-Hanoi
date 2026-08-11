"""Clase JuegoDeTorres: núcleo del dominio del juego de Torres de Hanói."""

from .disco import Disco
from .torre import Torre


class JuegoDeTorres:
    """Modela el estado del juego y sus reglas de movimiento/validación."""

    def __init__(self, num_discos):
        """Inicializa el juego con las 3 torres y los discos apilados.

        Args:
            num_discos (int): Cantidad de discos, debe ser mayor que 0.

        Raises:
            ValueError: Si num_discos no es un entero positivo.
        """
        if not isinstance(num_discos, int) or num_discos <= 0:
            raise ValueError("El número de discos debe ser un entero positivo.")

        self._num_discos = num_discos
        self._movimientos = 0

        # Crear las 3 torres.
        self._torres = {
            "A": Torre("A"),
            "B": Torre("B"),
            "C": Torre("C"),
        }

        # Apilar los discos en la torre inicial (A), del mayor al menor.
        for tamano in range(num_discos, 0, -1):
            self._torres["A"].apilar(Disco(tamano))

    @property
    def num_discos(self):
        """Devuelve la cantidad de discos del juego (solo lectura)."""
        return self._num_discos

    @property
    def movimientos(self):
        """Devuelve el número de movimientos realizados (solo lectura)."""
        return self._movimientos

    def obtener_torre(self, nombre):
        """Devuelve la torre solicitada.

        Args:
            nombre (str): Nombre de la torre ('A', 'B' o 'C').

        Returns:
            Torre: La torre correspondiente.

        Raises:
            ValueError: Si el nombre no es válido.
        """
        if nombre not in self._torres:
            raise ValueError(f"Torre inválida: {nombre}. Debe ser 'A', 'B' o 'C'.")
        return self._torres[nombre]

    def mover(self, origen, destino):
        """Valida y ejecuta un movimiento de un disco entre torres.

        Args:
            origen (str): Nombre de la torre de origen.
            destino (str): Nombre de la torre de destino.

        Raises:
            ValueError: Si el origen o destino son inválidos, o si la jugada
                        no es legal (origen vacío o disco mayor sobre menor).
        """
        torre_origen = self.obtener_torre(origen)
        torre_destino = self.obtener_torre(destino)

        if torre_origen.esta_vacia():
            raise ValueError(f"La torre {origen} está vacía, no hay disco que mover.")

        disco = torre_origen.ver_tope()
        tope_destino = torre_destino.ver_tope()
        if tope_destino is not None and disco.es_mayor_que(tope_destino):
            raise ValueError(
                f"No se puede mover un disco mayor sobre uno menor "
                f"en la torre {destino}."
            )

        # Ejecutar el movimiento (pop de origen, push en destino).
        disco_movido = torre_origen.retirar()
        torre_destino.apilar(disco_movido)
        self._movimientos += 1

    def esta_completado(self):
        """Devuelve True si todos los discos están en la torre destino 'C'."""
        return self._torres["C"].cantidad_discos() == self._num_discos