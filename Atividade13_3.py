#  Crie uma lista com o nome de 5 amigos convidados para uma noite de jogos.
#  Peça ao usuário para digitar um nome e use if nome in convidados:
#  para responder se a entrada está liberada ou barrada, exibindo também o total de convidados com len(). 

amigos = ["João", "Ana", "Edu", "Samuel", "Guilherme"]

nome = str(input("Quem seria vós mercê?  "))

if nome in amigos:
    print(f"Ok {nome}, seu nome consta na lista, pode entrar.")

else:
    print(f"Senhor(a) {nome}, você não consta na lista, por favor, vá e não volte mais.")


print("Total convidados: ", len(amigos))