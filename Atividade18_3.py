#  Guarde os 5 dias úteis da semana em uma tupla dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta").
#  Peça para o usuário digitar um número de 1 a 5,
#  converta para o índice correto (numero - 1) e exiba o dia correspondente. 

dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta")

x = int(input("Usuário, digite um número entre 1 a 5:  "))

x -= 1
print(dias_aula[x])