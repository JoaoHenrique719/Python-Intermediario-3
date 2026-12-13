# Crie um programa com fila = [] e um menu while True: com as opções:
# 1 - Adicionar pessoa (.append), 2 - Chamar próximo (.pop(0)), 3 - Mostrar fila, 4 - Sair.
#  Antes de usar .pop(0), verifique com if len(fila) > 0: para evitar que o programa quebre se a fila estiver vazia. 

fila = []
while True:
    print(f"1 - Adicionar pessoa. \n 2 - Chamar o próximo. \n 3 - Mostrar a fila. \n 4 - Sair")
    escolha = int(input("Escolha a opção:"))

    if escolha == 1:
        nome = input("Qual o nome da pessoa: ")
        fila.append(nome)

    elif escolha == 2:
        fila.pop(0)
        print("O próximo da fila já foi chamado.")

    elif escolha == 3:
        print("A fila está a seguir:")
        print(fila)

    elif escolha == 4:
        print("Encerrando.")
        break

    else:
        print("Faça uma escolha válida.")