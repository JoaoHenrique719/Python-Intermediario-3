# Crie inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"].
#  Mostre a lista na tela, peça ao jogador para digitar o número do índice (0 a 3) do item que deseja usar,
#  remova-o com .pop(indice) e exiba o item consumido e o que restou no inventário. 

inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]

print("Inventário:")
for i, item in enumerate(inventario):
    print(f"{i} - {item}")

indice = int(input("\nDigite o número do item que deseja usar (0 a 3): "))

item_usado = inventario.pop(indice)

print("Item consumido:", item_usado)
print("Inventário restante:", inventario)