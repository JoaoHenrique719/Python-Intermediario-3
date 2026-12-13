#  Peça via input() o dano de 3 ataques consecutivos (convertidos para int()),
#  guarde cada um em uma variável (golpe1, golpe2, golpe3), organize todos dentro de
#  danos = array('i', [golpe1, golpe2, golpe3]) e use um for para somar e exibir o dano total do combo. 

from array import array
golpe1 = int(input("Valor do primeiro golpe:  "))
golpe2 = int(input("Valor do segundo golpe:  "))
golpe3 = int(input("Valor do terceiro golpe:  "))

danos = array('i', [golpe1, golpe2, golpe3])

total = 0
for dano in danos:
    total += dano

print("Dano total: ", total)