#  Como o array nativo não aceita palavras inteiras nem booleanos, crie duas listas homogêneas:
#  fases = ["Floresta", "Caverna", "Castelo", "Vulcão"] e concluidas = [True, True, False, False].
#  Use um for com range(len(fases)) e um if/else para mostrar o status ("Concluída" ou "Bloqueada") de cada fase. 

fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]
concluidas = [True, True, False, False]
for i in range(4):
    print(f"O nivel de {fases[i]} foi completado: {concluidas[i]}")
    if concluidas[i] == True:
        print("A fase foi concluida com sucesso.")
    else:
        print("A fase ainda não foi completada.")