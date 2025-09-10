valorCompra=float( input ('digite o valor da compra do cliente'))

if valorCompra >= 100:
    desconto=float(valorCompra - (valorCompra/10))
    print('valor da compra com desconto é´:', desconto)
else:
    print('valor da compra sem desconto:'  ,valorCompra)