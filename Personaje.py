class NPC:
    def __init__(self, nombre, rol):
        self.nombre = nombre
        self.rol = rol


class Conan:

    def __init__(self, nombre, clase, espada, escudo,
                 equipo_especial, vidas=3, resistencia=1000,
                 habilidades=None, poder=1000, oficio="Guerrero",
                 poder_equipo=500, tipo_armadura="Armadura de cuero",
                 dano=1000, arma_leyenda=5000, npc_acompanante=None):

        self.nombre = nombre
        self.clase = clase
        self.espada = espada
        self.escudo = escudo

        #self de conan
        self.equipo_especial = equipo_especial
        self.vidas = vidas
        self.resistencia = resistencia
        self.habilidades = habilidades if habilidades else []
        self.poder = poder
        self.oficio = oficio
        self.poder_equipo = max(500, poder_equipo)  
        self.tipo_armadura = tipo_armadura
        self.dano = dano
        self.arma_leyenda = arma_leyenda   
        self.npc_acompanante = npc_acompanante

    def hablar(self):
        print(f"{self.nombre} dice: ¡YO SOY CONAN EL BARBARO!")
        print(f"Clase: {self.clase}")
        print(f"Espada: {self.espada}")
        print(f"Escudo: {self.escudo}")
        print(f"Equipo especial: {self.equipo_especial}")
        print(f"Vidas: {self.vidas}")
        print(f"Resistencia: {self.resistencia}")
        print(f"Habilidades: {', '.join(self.habilidades) if self.habilidades else 'Ninguna'}")
        print(f"Poder: {self.poder}")
        print(f"Oficio: {self.oficio}")
        print(f"Poder del equipo: {self.poder_equipo}")
        print(f"Tipo de armadura: {self.tipo_armadura}")
        print(f"Daño base: {self.dano}")
        print(f"Nivel del arma legendaria: {self.arma_leyenda}")
        if self.npc_acompanante:
            print(f"Acompañante: {self.npc_acompanante.nombre} ({self.npc_acompanante.rol})")


#acompañante subotai (npc)
subotai = NPC("Subotai", "Arquero hirkaniano y ladron profesional")

#informacion de conan
conan = Conan(
    nombre="Conan",
    clase="GUERRERO",
    espada="Espada Atlanteana",
    escudo="Escudo Cimero",
    equipo_especial="Collar de Serpiente",
    resistencia=1200,
    habilidades=["Fuerza Sobrehumana", "Resistencia Extraordinaria"],
    poder=2500,
    oficio="Mercenario",
    poder_equipo=700,
    tipo_armadura="Armadura de acero",
    dano=1800,
    arma_leyenda=15000,
    npc_acompanante=subotai
)

print(f"El nombre del personaje es: {conan.nombre}")
conan.hablar()
