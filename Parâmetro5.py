print("--- Exercício 5 ---")

""" Defina uma função chamada concatenar_strings que aceite duas strings e um parâmetro nomeado separador com um valor padrão de espaço. 
A função deve retornar as duas strings concatenadas com o separador entre elas. """

def concatenar_strings(string1:str, string2:str, separador:str="") -> str:
    # Retorma a concatenação de duas strings.
    return string1 + separador + string2

a = input("Primeira string: ")
b = input("Segunda string: ")

opcao = input("Deseja informar um separador? s/n").upper()
if opcao == "S":
    s = input("Digite o Separador: ")
    print(concatenar_strings(a, b, s))
else:
    print(concatenar_strings(a, b))