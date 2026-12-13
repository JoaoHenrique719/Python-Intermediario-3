# Crie um sistema completo que integre todos os organizadores em um único código: 

from array import array

OURO_INICIAL = 100

heroi = ("Aventureiro", "Guilda de Bronze")

produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])

mochila = []
ouro = OURO_INICIAL

print(f"Bem-vindo à loja, {heroi[0]} da {heroi[1]}!")

while True:
    print(f"\nOuro atual: {ouro:.2f}")
    print("Catálogo:")
    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]} (R$ {precos[i]:.2f})")

    escolha = int(input("Qual item deseja comprar? (-1 para sair): "))

    if escolha == -1:
        break

    if 0 <= escolha < len(produtos):
        if ouro >= precos[escolha]:
            ouro -= precos[escolha]
            mochila.append(produtos[escolha])
            print(f"Você comprou: {produtos[escolha]}!")
        else:
            print("Ouro insuficiente para esse item.")
    else:
        print("Opção inválida!")

print("\n===== FICHA DO HERÓI =====")
print("Nome:", heroi[0])
print("Guilda:", heroi[1])
print("Itens comprados:")
if len(mochila) == 0:
    print("- Nenhum item")
else:
    for item in mochila:
        print("-", item)
print(f"Ouro restante: {ouro:.2f}")