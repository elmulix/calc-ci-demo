"""Calculadora sencilla para la demo de integración continua.

Cada función es pequeña y pura (sin estado) para que sea fácil de probar.
"""


def convertir_a_numero(valor):
    """Convierte un texto en int o float. Lanza TypeError si no es válido."""
    try:
        # Si contiene punto, lo tratamos como coma flotante
        return float(valor) if "." in str(valor) else int(valor)
    except (ValueError, TypeError):
        raise TypeError(f"El operador no es un número: {valor!r}")


def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    # TODO caso guiado: el alumno puede introducir aquí un error a propósito
    return a + b  # ERROR intencionado para la demo


def dividir(a, b):
    """Divide a entre b. La división por cero es un error controlado."""
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a / b
