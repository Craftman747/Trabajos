#Ejercico de suma, resta, multiplicacion y division con funciones

def Sumar(a, b):
    return a + b
def Restar(a, b):
    return a - b
def Multiplicar(a, b):
    return a * b
def Dividir(a, b):
    if b != 0:
        return a / b
    else:
        return ("Error: no se puede divir por cero")
while True:
 print ("---- Bienvendio a programa de funciones -------")
 print ("1. sumar")
 print ("2. restar")
 print ("3. multiplicar")
 print ("4. division")
 print ("5. salir")
 Elegir = input("Elegir una opcion: ")
 a = float(input("Ingrese numero 1: "))
 b = float(input("Ingrese numero 2: "))
 if Elegir == "5":
     print ("Saliendo")
     break 
 elif Elegir == "1":
     print ("resultado:", Sumar(a,b))
 elif Elegir == "2":
     print ("resultado:", Restar(a,b))
 elif Elegir == "3":
     print ("resultado:", Multiplicar(a,b))    
 elif Elegir == "4":
     print ("resultado:", Dividir(a,b))
 else:
     print ("opcion no valida")            