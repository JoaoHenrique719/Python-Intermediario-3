#  Importe o módulo array (from array import array) e crie placares = array('i', [150, 320, 480, 900]).
#  Peça uma nova pontuação inteira ao jogador, adicione ao final do array com .append()
#  e exiba todas as pontuações registradas. 

from array import array
placares = array('i', [150, 320, 480, 900])
print(placares)

x = int(input("Adicione um novo valor a lista: "))

placares.append(x)
print(array)