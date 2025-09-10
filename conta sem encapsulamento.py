class ContaSemEncapsulamento:
    def __init__(self, titular, saldo, senha):
        self.titular = titular
        self.saldo = saldo
        self.senha = senha
    
    def ver_saldo(self, senha_digitada):
        if senha_digitada == self.senha:
            print(f"Saldo de {self.titular}: R${self.saldo:.2f}")
        else:
            print("Senha incorreta! Acesso negado.")
#teste        
conta1 = ContaSemEncapsulamento("Renato", 12000.00, "5943")

# consulta com a senha incorreta
conta1.ver_saldo("5943")

#alterando dado diretamente (problema)
conta1.saldo = 999_999.00
conta1.senha = "0000"
conta1.titular = "Novo Titular"

#consulta coma senha alterada para indevidamente
conta1.ver_saldo("0000")