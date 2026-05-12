from abc import ABC, abstractmethod # Importando a Classe

class SomAnimal(ABC): #Interface
    @abstractmethod 
    def emitir_som(self):
        pass

class Animal():
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    def apresentar(self):
        print("Ola, meu nome e %s e tenho %d anos" % (self.__nome, self.__idade))

    @abstractmethod 
    def emitir_som(self):
        pass

class Cachorro(Animal, SomAnimal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.__raca = raca

    def emitir_som(self):
        print("Au au")

class leao(Animal, SomAnimal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
    
    def emitir_som(self):
        print("roam")    

class Coelho(Animal, SomAnimal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
    
    def emitir_som(self):
        print("coim coim")    



        
c1 = Cachorro("pitoco", 4, "Vira lata")
l1 = leao("leery", 16)
c2 = Coelho("martins axel", 2)

c1.apresentar()
l1.apresentar()
c2.apresentar()

c1.emitir_som()
l1.emitir_som()
c2.emitir_som()