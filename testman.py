class Soldado_Colombiano:
    def __init__(self, nombre, rango, ID, peloton):
        self.nombre = nombre
        self.rango = rango
        self.ID = ID
        self.peloton = peloton


class Raso(Soldado_Colombiano):
    def __init__(self, nombre, rango, ID, peloton, alias, Tservido, Tprestar):
        super().__init__(nombre, rango, ID, peloton)
        self.alias = alias
        self.Tservido = Tservido
        self.Tprestar = Tprestar


class Cabo(Soldado_Colombiano):
    def __init__(self, nombre, rango, ID, peloton, Tprestar):
        super().__init__(nombre, rango, ID, peloton)
        self.Tprestar = Tprestar


class Sargento(Soldado_Colombiano):
    def __init__(self, nombre, rango, ID, Cpeloton):
        super().__init__(nombre, rango, ID, Cpeloton)
        self.Cpeloton = Cpeloton


class Teniente(Soldado_Colombiano):
    def __init__(self, nombre, rango, ID, peloton, Aoficiales):
        super().__init__(nombre, rango, ID, peloton)
        self.Aoficiales = Aoficiales


class General(Soldado_Colombiano):
    def __init__(self, nombre, rango, ID, peloton, batallon):
        super().__init__(nombre, rango, ID, peloton)
        self.batallon = batallon


Soldado1 = Raso("Jose", "Raso", "3018308103", "Bravo", "ElPibe", "2 meses", "8 meses")
Soldado2 = Cabo("Ramirez", "Cabo", "49284928492", "Alpha", "7 meses")
Soldado3 = Sargento("Monica", "Sargento", "1030193019", "Charlie")
Soldado4 = Teniente("Carlos", "Teniente", "984294829", "Sigma", "19")
Soldado5 = General("Sebastian", "General", "0409240109", "Beta", "Batallon de Santander")

print(f"El ID del cabo es: {Soldado2.ID}")
print(f"El nombre del sargento es: {Soldado3.nombre}")
print(f"El pelotón del teniente es: {Soldado4.peloton}")
print(f"El alias del raso es: {Soldado1.alias}")
print(f"El batallón del general es: {Soldado5.batallon}")




