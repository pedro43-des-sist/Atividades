class Produto:
    def __init__(set, nome, preco, estoque):
        self.__nome = ""
        self.__preco = 0.0
        self.__estoque = 0
        self.set_nome(nome)
        self.set_estoque(preco)
        self.set_estoque(estoque)

    def get_nome(self): return self.__nome
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque

    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("Nome fora do escopo, operaçao invalida")

    def set_preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print("Preco nao pode se negativo.")

    def set_estoque(self, qtd):
        if qtd >= 0:
            self.__estoque = qtd
        else:
            print("Estoque nao pode ser nagativo.")

    def exibir(self):
        print(f"Produto: {self.get_nome()}")
        print(f"Preco: R$ {self.get_preco():. 2f}")
        print(f"Estoque:{self.get_estoque()}unidades")



class Animal:
    def __init__(self, nome):
        self.__nome = nome

    def get_nome(self):
        return self.__nome

    def emitir_som(self):
        return "..."

class Cachorro(Animal):        # herda de Animal
    def __init__(self, nome, raca):
        super().__init__(nome) # chama __init__da superclasse
        self.__raca = raca

    def get_raca(self):
        return self.__raca

    def emitir_som(self):      #sobrescreve o metodo
        return "AU au!"

dog = Cachorro("Rex", "Labrador")
print(dog. get_nome())   #Rex (herdado)
print(dog. emitir_som()) #Au au! (sobrescrito)




from datetime import date
class ProdutoPerecivel(Produto):       #herda de Produto
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade

    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):      #valida o tipo
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date(aaaa,mm,dd)")


    def esta_vencido(self):
        #Retorna True se o produto esta vencido.
        return date.today() > self.__validade

    def exibir(self):
        return super().exibir()
        print(f"Validade: {self.__validade}")
        if self.esta_vencido():
            print("PRODUTO VENCIDO!")
        else:
            print("Produto dentro do prazo.")


    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self)
        super().exibir()
        print(f"Validade:{self.__validade}")
        status = "VENCIDO" if self.esta_vencido() else "No prazo"
        print(f"Status: {status}")

pp1 = ProdutoPerecivel("Macarrao", 55, 10, date(2026, 10, 20))
pp1.exibir


class ProdutoEletronico(Produto):
    def __init__(nome, preco, estoque, garantia_meses):
        super().__init__(nome, preco)
        self
