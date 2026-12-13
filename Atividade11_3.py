#  Crie a lista fila = ["Ana", "Pedro", "João"].
#  Use input() para perguntar o nome de um novo aluno que chegou e coloque-o no final da fila com .append().
#  Em seguida, atenda o primeiro da fila usando .pop(0), mostrando quem saiu para lanchar e como a fila ficou. 

fila = [ "Ana", "Pedro", "João"]
print(fila)

nome = input("Qual o nome do aluno que chegou por último na fila?  ")
fila.append (nome)

print("Ok, já conversei com  o primeiro da fila, como ficou agora?")

fila.pop(0)
print(fila)