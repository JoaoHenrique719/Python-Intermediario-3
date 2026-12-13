# Comece com uma lista vazia carrinho = [].
#  Crie um laço while True: que peça o nome de um produto ao usuário;
#  se ele digitar "fim", encerre o loop com break, senão adicione o produto com .append().
#  Ao final, use um laço for para listar todos os itens comprados. 

carrinho = []

while True:
    comprar = str(input("O que devemos levar?"))

    if comprar == "fim":
        break

    carrinho.append (comprar)
    

print("\nItens comprados:")
for item in carrinho:
    print("-", item)