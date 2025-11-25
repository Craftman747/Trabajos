# Parcial 3er corte
# Gestor de vehiculos

# Clase padre
class vehiculo:
    def __init__(self, marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad_actual = velocidad_actual
        self.velocidad_maxima = velocidad_maxima
        self.tiempo_de_frenado = tiempo_de_frenado

    def acelerar(self):
        print("")
        print(f"El {self.modelo} alcanza una velocidad máxima de: {self.velocidad_maxima} km/h")
        print("-----")

    def frenar(self):
        print("")
        print(f"El {self.modelo} logra frenar en: {self.tiempo_de_frenado} segundos")
        print("-----")

    def mostrar_info(self):
        print("")
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Año:", self.año)
        print("Velocidad actual:", self.velocidad_actual)
        print("----------")


#------------Clases hijas------------
class carro(vehiculo):
    def __init__(self, marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado, num_de_puertas):
        super().__init__(marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado)
        self.num_de_puertas = num_de_puertas


class moto(vehiculo):
    def __init__(self, marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado, cilindraje):
        super().__init__(marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado)
        self.cilindraje = cilindraje


class bicicleta(vehiculo):
    def __init__(self, marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado, tipo):
        super().__init__(marca, modelo, año, velocidad_actual, velocidad_maxima, tiempo_de_frenado)
        self.tipo = tipo


# Objetos
Auto1 = carro("Volkswagen", "Polo", "2015", "65", "95", "2", "4")
Auto2 = carro("Ford", "Victor", "2017", "40", "80", "1", "4")

Moto1 = moto("Honda", "L6", "2019", "20", "60", "1", "200cc")
Moto2 = moto("BMW", "SR8", "2020", "23", "55", "2", "250cc")

bicicleta1 = bicicleta("Trek", "ARB4", "2021", "15", "30", "2", "Urbana")
bicicleta2 = bicicleta("Scott", "CL2", "2023", "17", "35", "3", "Montañosa")


# Listado
vehiculos = [Auto1, Auto2, Moto1, Moto2, bicicleta1, bicicleta2]


# Función para mostrar vehículos
def listado_de_vehiculos():
    print("\n--- LISTADO DE VEHÍCULOS ---")
    for v in vehiculos:
        v.mostrar_info()


#------------- MENÚ --------------
print("-----------!!-----------")
print("Gestor de vehiculos\n")
print("1. Visualización de vehículos")
print("2. Simulación de arranque de vehículos")
Alpha = input("\n¿Qué opción desea elegir?: ")


# Opción 1 -> Ver vehículos
if Alpha == "1":
    listado_de_vehiculos()


# Opción 2 -> Elegir un vehículo para acelerar/frenar
elif Alpha == "2":
    print("\n--- VEHÍCULOS DISPONIBLES ---")
    for i, v in enumerate(vehiculos):
        print(f"{i+1}. {v.modelo} ({v.marca})")

    seleccion = int(input("\nSeleccione un vehículo por número: "))

    if 1 <= seleccion <= len(vehiculos):
        vehiculo_elegido = vehiculos[seleccion - 1]
        print(f"\nSimulando vehículo: {vehiculo_elegido.modelo}\n")

        vehiculo_elegido.acelerar()
        vehiculo_elegido.frenar()
    else:
        print("Opción inválida")

else:
    print("Opción no válida.")











