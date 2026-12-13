#  Crie precos = array('f', [5.50, 3.25, 12.00, 7.80]) usando ponto decimal.
#  Peça o código do lanche (0 a 3) e o valor em dinheiro que o aluno tem.
#  Use if/else para calcular o troco ou avisar quanto dinheiro falta. 
from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])

escolha = int(input("Escolha o lanche (0 a 3): "))

dinheiro = float(input("Quantos reais você tem? "))
valor = precos[escolha]
if dinheiro >= valor:
    troco = dinheiro - valor
    print("Aqui está o seu lanche, e o seu troco é de ", troco)

else:
    print("O dinheiro não é o suficiente.")