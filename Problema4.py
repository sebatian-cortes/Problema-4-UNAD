print("Bienvenido al bosque encantado, te encuentras a la entrada del bosque y debes decidir como seguir tu aventura")

opcion = input("Elige el numero de tu opcion seleccionada: \n 1. entrar al bosque encantado. \n 2. usar objeto magico. \n 3. Salir del juego\n")

if opcion == "1":
    print("Decides entrar al bosque encantado pero en el hay 2 caminos, uno iluminado y el otro a oscuras y debes elegir por cual continuar tu aventura.")

    camino = input("Elige el camino por el cual continuar: \n 1. Entrar al camino iluminado. \n 2. Entrar al camino oscuro.\n")

    if camino == "1":
        print("Decides entrar al camino iluminado y al final de este encuentras un hermoso lago tan agradable que podrias descansar un rato en el para recuperar energias.")

        descansar = input("Deseas descansar en el  lago? \n 1. si. \n 2. no.\n")

        if descansar == "1":
            print("Decides descansar un par de horas y recuperas 30 de energia.\nSigues tu aventura de manera exitosa\nFin del juego")
        elif descansar == "2": 
            print("Decides no descansar y continuas tu viaje.\nSigues tu aventura de manera exitosa\nFin del juego")
        else:
            print("Al no decidir ninguna opcion te regresas por donde llegaste y acaba tu aventura.\nFin del juego")
    elif camino =="2":
        print("Entras en el camino oscuro y en el encuentras extrañas criaturas un tanto hostiles pero aun podrias negociar con ellos antes de luchar.")

        luchar = input("Deseas negociar con los monstruos antes que luchar? \n 1. Negociar \n 2. Luchar\n")

        if luchar== "1":
            print("Decides negociar y ganas 1 objeto magico gracias a ello, felicidades.\nSigues tu aventura de manera exitosa\nFin del juego")
        elif luchar == "2":
            print("Decides luchar con los monstruos y ganas pero pierdes 20 de energia por ello.\nSigues tu aventura de manera exitosa\nFin del juego")
        else:
            print("Al no decidir ninguna opcion los monstruos se van y acaba tu aventura.")
elif opcion == "2":
    print("Decides usar un objeto magico y buscas en tu mochila cual usar.")
    objeto = input("Elije un objeto para usar \n 1. Espada Magica \n 2. Escudo Magico \n 3. Pocion Magica\n")
    if objeto== "1":
        print("Usas la Espada Magica y tu fuerza aumenta +3.\nSigues tu aventura de manera exitosa\nFin del juego")
    elif objeto == "2":
        print("Usas el Escudo Magico y tu defensa aumenta +3.\nSigues tu aventura de manera exitosa\nFin del juego")
    elif objeto == "3":
        print("Usas la Pocion Magica y tu energia aumenta +30.\nSigues tu aventura de manera exitosa\nFin del juego")
    else:("No eliges ningun objeto y sigues tu camino.")
elif opcion == "3":
    print("Decides no entrar y te regresas a tu hogar \nFin del juego")
