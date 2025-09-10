import random

numero = random.randint(1,5)
tentativas = 0

while True:
    palpite = int(input("digite um numero de um 1 até 5: "))
    tentativas += 1
    if palpite < numero:
       print("o numero é maior")
    elif palpite > numero:
        print("o numero é menor")
    else: 
        print("voce acertou o numero")
    
    break