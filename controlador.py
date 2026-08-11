"""Clase Controlador: orquesta el flujo del juego de Torres de Hanói."""

from modelo import JuegoDeTorres
from vista import VistaConsola


class Controlador:
    """Controla el flujo del juego y coordina la vista con el modelo."""

    def __init__(self, juego, vista):
        """Inicializa el controlador con el modelo y la vista.

        Args:
            juego (JuegoDeTorres): El modelo del juego.
            vista (VistaConsola): La vista de consola.
        """
        self._juego = juego
        self._vista = vista

    def iniciar(self):
        """Ejecuta el bucle principal del juego.

        Muestra la bienvenida, el tablero y procesa las jugadas
        hasta que el jugador gane o decida salir.
        """
        self._vista.mostrar_bienvenida()

        while not self._juego.esta_completado():
            self._vista.mostrar_tablero(self._juego)
            entrada = self._vista.solicitar_jugada()

            if entrada.lower() == "salir":
                self._vista.mostrar_mensaje("Juego terminado. ¡Hasta pronto!")
                return

            try:
                origen, destino = self._parsear_entrada(entrada)
                self._juego.mover(origen, destino)
            except ValueError as error:
                self._vista.mostrar_mensaje(str(error))
            except IndexError as error:
                self._vista.mostrar_mensaje(str(error))

        # Victoria: mostrar tablero final y mensaje de felicitación.
        self._vista.mostrar_tablero(self._juego)
        self._vista.mostrar_victoria(self._juego)

    def _parsear_entrada(self, texto):
        """Convierte la entrada del usuario en origen y destino válidos.

        Args:
            texto (str): Entrada cruda, por ejemplo 'A C'.

        Returns:
            tuple: (origen, destino) como letras mayúsculas.

        Raises:
            ValueError: Si el formato no es válido.
        """
        partes = texto.split()

        if len(partes) != 2:
            raise ValueError(
                "Formato inválido. Usa dos letras separadas por espacio, ej: A C"
            )

        origen = partes[0].upper()
        destino = partes[1].upper()

        if origen not in "ABC" or destino not in "ABC":
            raise ValueError("Torres inválidas. Deben ser A, B o C.")

        if origen == destino:
            raise ValueError("El origen y el destino no pueden ser la misma torre.")

        return origen, destino