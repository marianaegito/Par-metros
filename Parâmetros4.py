print("--- Exercício 4 ---")

""" Crie uma função chamada enviar_email que aceite os parâmetros destinatario, assunto e corpo. 
O parâmetro assunto deve ter um valor padrão de "Sem assunto".
O parâmetro corpo deve ter um valor padrão de uma string vazia. 
A função deve imprimir as informações formatadas. Inclua uma docstring que explique brevemente o propósito da função. """

def enviar_email(destinatario: str, assunto: str= "Sem assunto", corpo: str="") -> None:
    # Função recebe informações para enviar um email.
    print("-"*30)
    print(f"Destinatario: {destinatario}")
    print(f"Assunto: {assunto}")
    print(f"Corpo: {corpo}")

d = input(("Informe o Destinatario: "))
a = input(("Informe o Assunto: "))
c = input(("Informe o Corpo: "))

enviar_email(d)
enviar_email(d, a)
enviar_email(d, a, c)
