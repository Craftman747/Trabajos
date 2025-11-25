#Ejercicio de arrays de python

empleados = {
    "dueño": "grandueño",
    "mesero": "meserosflash",
    "cajero": "supercajeros777"
}
menu = ["Picada", "Pollo asado", "Costillas de cerdo", "Arroz de Pollo"]
combos = ("Combo 1: Picada con gaseosa", 
          "Combo 2: Pollo asado con Papas fritas",
          "Combo 3: chicharron con yuca", 
          "Combo 4: Costillas de cerdo con Ensalada")
intentos = []
print("========== Bienvenido al sistema del pollo arabe =========")
usuario = input("Ingrese su puesto de trabajo: ")
contraseña = input("Ingrese su contraseña: ")
if usuario in empleados and empleados[usuario] == contraseña:
    print("======== acceso concedido. bienvenido", usuario)
    intentos.append([usuario, "correcto"])
    print("===== menu del dia ===== ")
    for plato in menu:
        print("-", plato)
    print("===== combos especiales =====")
    for combo in combos:
        print("-", combo)
else:
    print("usuario o contraseña incorrectos.")
    intentos.append([usuario, "incorrecto"])
print("historial de intentos:")
for intento in intentos:
    print(f"usuario:{intento[0]}-resultado:{intento[1]}")