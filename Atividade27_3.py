#  Crie um array vazio notas = array('f', []). Use um laço for de 4 voltas para pedir as notas bimestrais
#  (float) e inseri-las no array. Depois, some todas as notas, calcule a média e exiba "Aprovado" (>= 7.0),
#  "Recuperação" (>= 5.0) ou "Reprovado" (< 5.0). 
from array import array
notas = array('f', [])

for i in range(4):
    notas.append(int(input(f"Digite o valor da nota {i}: ")))

print(notas)