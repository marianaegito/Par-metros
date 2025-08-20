print("--- Exercício 3 ---")

""" Defina uma função chamada soma que aceite dois parâmetros numéricos (a e b) e retorne a soma desses números. 
Utilize anotações de tipos para indicar que os parâmetros e o retorno são do tipo float."""

def soma(a: float, b: float) -> float:
    # Função chamada soma que aceite dois parâmetros numéricos (a e b) e retorna a soma desses números.
    return a + b

a = float(input("Digite um valor: "))
b = float(input("Digite um valor: "))
somar = soma(a, b)

print(f"A soma dos valores são: {somar}")