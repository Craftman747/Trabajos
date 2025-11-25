class perro:

    def __init__(self, nombre, color, genero):
        self.nombre = nombre
        self.color = color
        self.genero = genero
    
    def hablar (self):
        print(f"{self.nombre} dice: wof! soy de color {self.color}.")

perro1 = perro ("coco","negro","macho")
perro2 = perro ("Kiriku","cafe","macho")
perro3 = perro ("alpha","blanca","hembra")

print (f"el nombre del perro1 es: {perro1.nombre}")
print (f"el color del perro2 es: {perro2.nombre}")
print (f"el genero del perro3 es: {perro3.nombre}")

perro1.hablar()
perro2.hablar()
perro3.hablar()