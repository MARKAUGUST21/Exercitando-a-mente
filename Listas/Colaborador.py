from abc import abstractproperty

class Colaborador:
    def __init__(self, nome, email, cpf, cargo, salario):
        self.nome = nome
        self.email = email
        self.cpf = cpf
        self.cargo = cargo
        self.salario = salario
        
    @property
    def nome(self):
        return self.__nome
    @nome.setter
    def nome(self, nome):
        self.__nome = nome
    @property
    def email(self):
        return self.__email
    @email.setter
    def email(self, email):
        self.__email = email
    @property
    def cpf(self):
        return self.__cpf
    @cpf.setter
    def cpf(self, cpf):
        self.__cpf = cpf
    @property
    def cargo(self):
        return self.__cargo