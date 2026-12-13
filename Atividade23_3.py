#  Peça o tempo (em segundos, float) de 3 voltas de um carro na pista,
#  armazene em variáveis separadas e depois coloque-as dentro de tempos = array('f', [...]).
#  Percorra o array exibindo cada tempo formatado com duas casas decimais (:.2f). 

from array import array

volta1 = float(input("Informe o tempo da primeira volta:  "))
volta2 = float(input("Informe o tempo da segunda volta:  "))
volta3 = float(input("Informe o tempo da terceira volta:  "))

tempos = array('f', [volta1, volta2, volta3])

for i, tempo in enumerate(tempos, start=1):
    print(f"Volta{i}: {tempo:.2f} s")