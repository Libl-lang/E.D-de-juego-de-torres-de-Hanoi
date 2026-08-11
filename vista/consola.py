"""Clase VistaConsola: interfaz de usuario del juego de Torres de Hanói."""


class VistaConsola:
    """Gestiona toda la interacción con la consola (entrada/salida).

    No contiene lógica de reglas del juego; solo presenta el estado
    y solicita las jugadas al usuario.
    """

    def mostrar_bienvenida(self):
        """Muestra el mensaje de bienvenida y las reglas del juego."""
        print("=" * 50)
        print("        JUEGO DE TORRES DE HANÓI")
        print("=" * 50)
        print("Reglas:")
        print("  - Mueve todos los discos de la torre A a la torre C.")
        print("  - Solo puedes mover un disco a la vez.")
        print("  - Nunca puedes colocar un disco mayor sobre uno menor.")
        print("  - Escribe la jugada como: A C  (origen destino)")
        print("  - Escribe 'salir' para terminar el juego.")
        print("=" * 50)

    def mostrar_tablero(self, juego):
        """Dibuja el estado actual de las 3 torres.

        Args:
            juego (JuegoDeTorres): El modelo del juego para leer su estado.
        """
        print()
        print(f"Movimientos: {juego.movimientos}")
        print("-" * 50)

        # Obtener los discos de cada torre (del fondo al tope).
        torres = {nombre: juego.obtener_torre(nombre) for nombre in "ABC"}
        max_discos = juego.num_discos

        # Dibujar de arriba hacia abajo.
        for nivel in range(max_discos - 1, -1, -1):
            fila = []
            for nombre in "ABC":
                torre = torres[nombre]
                discos = list(torre)
                if nivel < len(discos):
                    disco = discos[nivel]
                    fila.append(f"{str(disco):^{max_discos * 2 + 1}}")
                else:
                    fila.append(f"{'|':^{max_discos * 2 + 1}}")
            print("  ".join(fila))

        # Base de las torres.
        base = "  ".join(f"{'=' * (max_discos * 2 + 1)}" for _ in "ABC")
        print(base)
        etiquetas = "  ".join(f"{nombre:^{max_discos * 2 + 1}}" for nombre in "ABC")
        print(etiquetas)
        print("-" * 50)

    def solicitar_jugada(self):
        """Solicita y lee la jugada del usuario.

        Returns:
            str: La entrada cruda del usuario (ej. 'A C' o 'salir').
        """
        return input("Ingresa tu jugada (origen destino): ").strip()

    def mostrar_mensaje(self, texto):
        """Muestra un mensaje informativo o de error.

        Args:
            texto (str): El mensaje a mostrar.
        """
        print(f"  >> {texto}")

    def mostrar_victoria(self, juego):
        """Muestra el mensaje de victoria con el total de movimientos.

        Args:
            juego (JuegoDeTorres): El modelo del juego.
        """
        print()
        print("=" * 50)
        print("        ¡FELICIDADES! HAS GANADO")
        print("=" * 50)
        print(f"  Completaste el juego en {juego.movimientos} movimientos.")
        print("=" * 50)