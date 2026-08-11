"""Punto de entrada del juego de Torres de Hanói."""

from modelo import JuegoDeTorres
from vista import VistaConsola
from controlador import Controlador


def solicitar_numero_discos():
    """Solicita al usuario el número de discos con validación.

    Returns:
        int: El número de discos elegido.
    """
    while True:
        try:
            valor = input("¿Con cuántos discos deseas jugar? (1-8): ").strip()
            num = int(valor)
            if 1 <= num <= 8:
                return num
            print("  >> El número debe estar entre 1 y 8.")
        except ValueError:
            print("  >> Entrada inválida. Ingresa un número entero.")


def main():
    """Crea el modelo, la vista y el controlador, e inicia el juego."""
    num_discos = solicitar_numero_discos()

    juego = JuegoDeTorres(num_discos)
    vista = VistaConsola()
    controlador = Controlador(juego, vista)

    controlador.iniciar()


if __name__ == "__main__":
    main()