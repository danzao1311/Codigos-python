febre = input ("voce esta com febre ?(s/n")

if febre == "s":
    dor_de_cabeca = input ("voce esta com dor de cabeça (s/n)")
    if dor_de_cabeca == "s":
        print ("possivel diagnostico: gripe!")
    else:
        print("possivel diagnostico: infecçao de leve.")
else:
    cariza = input ("voce esta com ?(s/n)")
    if cariza == "s":
        print("possivel resfriado comum")
    else:
     print ("possivel diagnostico:estado normal ou outra condiçao")
