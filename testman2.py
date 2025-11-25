class Empleado:

    def __init__(self, nombre, posicion, ID):
        self.nombre = nombre
        self.posicion = posicion
        self.ID = ID

class Gerente(Empleado):

    def __init__(self, nombre, posicion, ID, salario):
        super().__init__(nombre, posicion, ID)
        self.salario = salario
    
    def hablar (self):
        print(f"{self.nombre} dice: Mi posicion es de {self.posicion} y mi ID es {self.ID}")

class empleado_ordinario(Empleado):

    def __init__(self, nombre, posicion, ID, salario, Htrabajo):
        super().__init__(nombre, posicion, ID)
        self.salario = salario
        self.Htrabajo = Htrabajo

gerente1 = Gerente ("001","gerente","Mina","2SLMV")
empleado1 = empleado_ordinario ("002","empleado","andres","2SMLV", "40 semanales")

print(f"El nombre del gerente es:{gerente1.nombre} ")
print(f"El salario del empleado es:{empleado1.salario} ")