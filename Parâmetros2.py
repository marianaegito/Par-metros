print("--- Exercício 2 ---")

""" Crie uma função chamada calcular_area_retangulo que aceite dois parâmetro base e altura, ambos com valores padrão iguais a 1. 
A função deve retornar a área do retângulo. """

def calcular_area_retangulo(base: int=1 , altura: int=1) -> int:
    # Calcula e retorna a área de um retângulo.
    return base * altura

base = int(input("Base: "))
altura = int(input("Altura: "))

# Ultiliza valores default da função.
area = calcular_area_retangulo()
print(f"Àrea do retangulo: {area}")

# Ultiliza valores informados pelo usuário
area = calcular_area_retangulo(base, altura)
print(f"A área do retângulo é: {area}")
