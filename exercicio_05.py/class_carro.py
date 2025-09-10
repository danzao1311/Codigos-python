#class> palaavra chave no python para definir uma classe 

#Carro > nome que demos á classe. por convenção começa com letra maiuscula se for nome composto, usamos camel case ex: minha casa

class Carro: 
    #def =  palavra chave que define uma função função ou métado no Python  
    '''__initi__ = método contrutor da classe.Ele é chamado automaticamente quando criamos a classe com um novo objeto. serve para inicializar atributos do objeto.'''
    #self = Uma referéncia ao próprio objeto que está sendo criado

    def __init__(self,marca,modelo):
        self.marca = marca
        self.modelo = modelo
    
    def acelerar (self):
             print(f"O carro) {self.marca} {self.modelo} esta acelerado")
        

# criando dois objetos diferentes
carro1 = Carro ("toyota" , "corolla")
carro2 = Carro ("honda" , "civic")
carro3 = Carro ("hyundai" , "hb20")

# chamando metodos 
carro1.acelerar() # usa os atributos do carro1
carro2.acelerar() # usa os atributos do carro2
carro3.acelerar() # usa os atributos do carro3