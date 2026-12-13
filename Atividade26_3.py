# Defina uma constante  LIMITE_VELOCIDADE = 80 e um array registros = array('i', [65, 80, 95, 110, 72]).
# Percorra o array com um for e use if/elif/else para classificar cada veículo
# ("Dentro do limite", "Multa leve" até 100 km/h, ou "Multa grave" acima de 100 km/h).

from array import array
Limite_velocidade = array('i', [65, 80, 95, 110, 72])

for i in range(5):
    print(f"Velocidade do veículo:  {Limite_velocidade[i]}")
    if Limite_velocidade[i] <= 80:
        print("Velocidade dentro do limite.")

    elif Limite_velocidade[i] <= 100:
        print("Multa leve ao veiculo.")

    else:
        print("Multa grave.")