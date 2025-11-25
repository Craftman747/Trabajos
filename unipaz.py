#Ejercicio de python guardar usuarios y contraseñas

usuarios = {
    "profesor": "unipaz777",
    "pava": "barranca76"
}
def registrar_usuario():
    print("-----registro de usuario-----")
    nombre = input("ingrese un nombre de usuario: ")

    if nombre in usuarios:
        print("el usuario ya existe, intente con otro nombre")
    else:
        contraseña = input("ingrese una contraseña: ")
        usuarios[nombre] = contraseña
        print("usuario registrado con exito.")
def login():
    print("-----login----")
    nombre = input("Ingrese su nombre de usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if nombre in usuarios and usuarios[nombre] == contraseña:
        print(f"bienvenido {nombre}, has iniciado sesion correctamente")
    else:
        print("usuario o contraseña incorrectos.")
def menu():
    while True:
        print("----- menu-------")
        print("1. login")
        print("2. registrar usuario")
        print("3. salir")
        opcion = input("seleccione una opcion: ")
        if opcion == "1":
            login()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            print("Saliendo")
            break
        else:
            print("opción no valida, intente otravez")
menu()
