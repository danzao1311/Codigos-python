import random

numero = random. randint(1,5)

tentativa = 0

while tentativa <5:

     palpite = int (input("digite o seu palpite 1 ate 5: "))
     tentativa +=1

     if palpite == numero:
      print("voce acertou o numero: ")
      break
     
     elif palpite < numero:
        print("o numero é maior")

     else: 
        print("O numero é menor")

        if palpite !=numero: 
           print(f"fim de jogo!o numero era {numero}")