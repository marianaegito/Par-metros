print("--- Exercício 6 ---")

""" Crie uma função chamada comprar_produto que aceite dois parâmetros nomeados: produto e quantidade. 
O parâmetro produto deve ter um valor padrão de "produto desconhecido" e o parâmetro quantidade deve ter um valor padrão de 1. 
A função deve retornar uma mensagem indicando a compra do produto na quantidade especificada. """

def comprar_produto(produto: str= "Produto deconhecido", quantidade: int = 1) -> str:
    return f