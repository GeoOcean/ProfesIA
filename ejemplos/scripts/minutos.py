"""Calcula los minutos que hay en un número de horas.

Ejecutar en la terminal pasando las horas como parámetro:
    python scripts/minutos.py 2.5
"""

import sys


def horas_a_minutos(horas: float) -> float:
    """Devuelve los minutos equivalentes a `horas`."""
    return horas * 60


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python minutos.py <horas>")
        sys.exit(1)

    try:
        horas = float(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' no es un número válido")
        sys.exit(1)

    minutos = horas_a_minutos(horas)
    print(f"{horas:g} horas son {minutos:g} minutos")
