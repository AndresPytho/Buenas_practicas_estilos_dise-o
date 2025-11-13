"""
Módulo: verificar_par_impar
Autor: [Tu nombre]
Descripción: Este script determina si un número ingresado es par o impar.
"""

def es_par(numero):
    """
    Determina si un número es par o impar.

    Parámetros:
        numero (int): Número entero a evaluar.

    Retorna:
        bool: True si el número es par, False si es impar.
    """
    return numero % 2 == 0


# --- Prueba de la función ---
if __name__ == "__main__":
    numero_prueba = 7

    if es_par(numero_prueba):
        print(f"El número {numero_prueba} es par.")
    else:
        print(f"El número {numero_prueba} es impar.")