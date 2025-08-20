print("--- Exercício 1 ---")

""" . Escreva uma função chamada mostrar_informacoes que aceite três parâmetros nomeados: nome, idade e cidade. 
A função deve imprimir uma mensagem formatada com essas informações. """

def mostrar_informacoes(nome: str, idade: str, cidade: str) -> None:
    # Exibe informações de um usuário.
    print(f"Seu nome é {nome}")
    print(f"Seu idade é {idade}")
    print(f"Sua cidade é {cidade}")

n = input("Nome: ")
i = int(input("Idade: "))
c = input("Cidade: ")

# Parâmetros nomeados
mostrar_informacoes(cidade=c, nome=n, idade=i)