#   Crie duas tuplas representando posições (x, y) em um mapa 2D:
#  ponto_inicial = (10, 20) e bau_tesouro = (85, 140).
#  Calcule a distância horizontal (bau_tesouro[0] - ponto_inicial[0]) e a vertical (bau_tesouro[1] - ponto_inicial[1])
#  e mostre quantos passos o herói precisa dar. 

ponto_inicial = (10, 20)
bau_tesouro = (85, 140)

distancia_horizontal = (ponto_inicial[0]) - (bau_tesouro[0])
distancia_vertical = (ponto_inicial[1]) - (bau_tesouro[1])

print(f"O herói precisa dar um total de {distancia_horizontal} para o lado para chegar ao baú.")
print(f"O herói precisa dar um total de {distancia_vertical} para o cima ou baixo para chegar ao baú.")
