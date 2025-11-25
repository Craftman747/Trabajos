# AA01
# Partido de futbol (Palomas vs Cuyos)

#------------------ Clase Padre ------------------

class FutbolPlayer:

    def __init__(self, name, number, rol, goals=0, plays=0):
        self.name = name
        self.number = number
        self.rol = rol
        self.goals = goals
        self.plays = plays

    # Estadísticas de equipo Palomas
    def statisticsBirds(self):
        print("--------------0---------------")
        print("Estadísticas de los jugadores")
        print(">>> Equipo Palomas <<<\n")

    def statisticsPlayerBirds(self):
        print("Nombre:", self.name)
        print("Dorsal:", self.number)
        print("Rol:", self.rol)

    # Estadísticas de equipo Cuyos
    def statisticsRats(self):
        print("--------------0---------------")
        print("Estadísticas de los jugadores")
        print(">>> Equipo Cuyos <<<\n")

    def statisticsPlayerRats(self):
        print("Nombre:", self.name)
        print("Dorsal:", self.number)
        print("Rol:", self.rol)


#------------------ Clases hijas Equipo Palomas ------------------

class Goalkeeper(FutbolPlayer):
    def goalkeeperStatistics(self):
        print("\nGoles cometidos:", self.goals)
        print("Atajadas:", self.plays)
        print("----------\n")


class Lateral1(FutbolPlayer):
    def Lateral1Statistics(self):
        print("\nGoles cometidos:", self.goals)
        print("Bloqueos hechos:", self.plays)
        print("----------\n")


class Lateral2(FutbolPlayer):
    def Lateral2Statistics(self):
        print("\nGoles cometidos:", self.goals)
        print("Bloqueos hechos:", self.plays)
        print("----------\n")


class Midfielder(FutbolPlayer):
    def MidfielderStatistics(self):
        print("\nGoles cometidos:", self.goals)
        print("Pases hechos:", self.plays)
        print("----------\n")


class Forward(FutbolPlayer):
    def ForwardStatistics(self):
        print("\nGoles cometidos:", self.goals)
        print("Tiros al arco:", self.plays)
        print("----------\n")


#------------------ Objetos Palomas ------------------

midfielder = Midfielder("Luis Torres", "10", "Medio Campista", 0, 0)
midfielder.statisticsBirds()
midfielder.statisticsPlayerBirds()
midfielder.MidfielderStatistics()

forward = Forward("Jhon Price", "09", "Delantero", 0, 0)
forward.statisticsPlayerBirds()
forward.ForwardStatistics()


#------------------ Objetos Cuyos ------------------

L1 = Lateral1("Andres Reyes", "15", "Primer Lateral", 0, 0)
L1.statisticsRats()
L1.statisticsPlayerRats()
L1.Lateral1Statistics()

L2 = Lateral2("Samuel Rondoño", "26", "Segundo Lateral", 0, 0)
L2.statisticsPlayerRats()
L2.Lateral2Statistics()

mid2 = Midfielder("Carlos Alfonso", "10", "Medio Campista", 0, 0)
mid2.statisticsPlayerRats()
mid2.MidfielderStatistics()
