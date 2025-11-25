
def menu():
    while True:
        print("\n>>>>>>>>>>>> MENU PRINCIPAL <<<<<<<<<<<<")
        print("1. ver estadísticas del equipo Palomas")
        print("2. ver estadísticas del equipo Cuyos")
        print("3. salir")
        print("====================================")

        opcion = input("selecciona una opcion: ")

        if opcion == "1":
            print("\n>>>>>>>>>> ESTADISTICAS PALOMAS <<<<<<<<<<")
            goalkeeper.statisticsBirds()
            goalkeeper.statisticsPlayerBirds()
            goalkeeper.goalkeeperStatistics()

            Lateral1.statisticsPlayerBirds()
            Lateral1.Lateral1Statistics()

            Lateral2.statisticsPlayerBirds()
            Lateral2.Lateral2Statistics()

            midfielder.statisticsPlayerBirds()
            midfielder.MidfielderStatistics()

            forward.statisticsPlayerBirds()
            forward.ForwardStatistics()

        elif opcion == "2":
            print("\n>>>>>>>>> ESTADISTICAS CUYOS <<<<<<<<<")
            goalkeeper.statisticsRats()
            goalkeeper.statisticsPlayerRats()
            goalkeeper.goalkeeperStatistics()

            Lateral1.statisticsPlayerRats()
            Lateral1.Lateral1Statistics()

            Lateral2.statisticsPlayerRats()
            Lateral2.Lateral2Statistics()

            midfielder.statisticsPlayerRats()
            midfielder.MidfielderStatistics()

            forward.statisticsPlayerRats()
            forward.ForwardStatistics()

        elif opcion == "3":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente de nuevo.")

menu()