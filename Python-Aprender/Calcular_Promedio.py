"""
Módulo: calcular_promedio
Autor: [Tu nombre]
Descripción: Este script contiene una función que calcula el promedio
de tres notas numéricas proporcionadas por el usuario.
"""

def calcular_promedio(nota1, nota2, nota3):
    """
    Calcula el promedio de tres notas.
    
    Parámetros:
        nota1 (float): Primera nota.
        nota2 (float): Segunda nota.
        nota3 (float): Tercera nota.
    
    Retorna:
        float: Promedio de las tres notas.
    """
    promedio = (nota1 + nota2 + nota3) / 3
    return promedio


# --- Prueba de la función ---
if __name__ == "__main__":
    # Datos de ejemplo
    promedio_final = calcular_promedio(4.5, 3.8, 5.0)

    # Mostrar el resultado
    print(f"El promedio final del estudiante es: {promedio_final:.2f}")