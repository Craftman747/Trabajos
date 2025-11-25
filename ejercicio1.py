#Codigo: Converion de temperaturas (Celsius, Kelvin, Fahrenheit)

#Interfaz:
#1. Ingreso de la temperatura
#2. Decision de conversion

print ("<<< Sistema de conversion de temperaturas >>>")
alpha = float(input("determine la temperatura en grados celsius: "))
print (" 1. Celsius -> Fareinheit")
print (" 2. Celsius -> Kelvin")
print (" 3. Finalizar")
Choise = input(" Elija una opcion de las anteriores: " )

#Funciones y sus contenidos

def Choise_1 (alpha):
    return alpha * 9/5 + 32

def Choise_2 (alpha): 
    return alpha + 273.15 

#Finalizacion y resultado

if Choise == "1":
    print (" ha elejido la opcion 1")
    print (" Su resultado es: ", Choise_1(alpha) , "grados F°")
elif Choise == "2":
    print (" ha elejido la opcion 2")
    print (" Su resultado es: ", Choise_2(alpha), "grados K°")
else: 
    print (" Programa finalizado sin conversion alguna.")