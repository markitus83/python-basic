inGame = True
rooms = []
items = []
switches_value = "0000000"
chances = 3
lion_eat = False
code_solution = "4686"
code_tip = ""
win = False
print("""Bienvenido a mi juego de escape room. Estás en una habitación rodeada de 14 puertas.
Una de ellas es la puerta de tu libertad. Encuentra la correcta e introduce la contraseña de 4 dígitos.
Los dígitos se encuentran detrás de las otras 13 puertas. Encuéntralos y libérate.""")
while inGame:
    room_number = input("¿Qué puerta quieres abrir? (0-13)\n")
    if room_number == "-1":
        print("Tu historia hasta ahora:")
        for i in range(len(items)):
            print("En la habitación", rooms[i], ":", items[i])
    if room_number == "0":
        if "llave" not in items:
            print("""Encuentras una habitación oscura. Rodeando la pared, buscas un interruptor...
                Finalmente, enciendes la luz y te das cuenta de que la habitación está vacía. 
                Solo hay una bombilla colgada en el centro. 
                Parece que hay algo dentro. La desenroscas y la rompes. 
                Ahora vuelve a estar oscuro, así que debes buscar entre los fragmentos. 
                Te cortas, pero encuentras una llave en el suelo. 
                La guardas en el bolsillo y sales de la habitación.""")
            items.append("llave")
            rooms.append(room_number)
            if "caja cerrada" in items:
                print("Espera. Ya tienes una caja con cerradura.")
                print("Abres la caja y ves que es una nevera pequeña con carne cruda. Quizás alguien pueda usar eso.")
                items.append("carne cruda")
                rooms.append(room_number)
        else:
            print("Ya has recogido la llave de la bombilla. Aquí no queda nada.")
    if room_number == "1":
        print("""Ves un cuadro escalofriante en la pared. 
            A la izquierda, un león está de pie en una silla cambiando una bombilla rota. 
            A la derecha, un payaso está de pie frente a un tablero, intentando resolver una ecuación compleja.""")
        if "pintura" not in items:
            items.append("pintura")
            rooms.append(room_number)
    if room_number == "2":
        if "1010011" not in items:
            print("Ves una serie de números en la pared. Quizás sirvan para algo: 1010011")
            items.append("1010011")
            rooms.append(room_number)
        else:
            print("Este es el mismo código que viste antes.")
    if room_number == "3":
        if "video gatito" not in items:
            print("""Hay un video proyectado en la pared. 
                Un gato pequeño entra corriendo a la cocina y come de un tazón. 
                El tazón tiene un número 2.""")
            items.append("video gatito con número 2")
            rooms.append(room_number)
        else:
            print("""Hay un video proyectado en la pared. 
                Un gato pequeño entra corriendo a la cocina y come de un tazón. 
                El tazón tiene un número 2.""")
    if room_number == "4":
        if "tablero con 7 bombillas" not in items:
            print("""Entras en la habitación y encuentras un tablero vacío en la pared con siete bombillas encima. 
                Por desgracia, no encuentras ningún interruptor. 
                Quizás puedas encontrarlos en otro lugar.""")
            items.append("tablero con 7 bombillas")
            rooms.append(room_number)
        else:
            if switches_value == "1010011":
                print("Los interruptores brillan agradablemente y lentamente aparece un número 6 en el tablero.")
                if "bombillas con dígito 6" not in items:
                    items.append("bombillas con dígito 6")
                    rooms.append(room_number)
    if room_number == "5":
        if "ecuación" not in items:
            print("""Hay una ecuación en la pared. x = 10111 - 10001
                ¿Cómo podría ser x un número de un solo dígito?""")
            items.append("ecuación")
            rooms.append(room_number)
        else:
            print("La ecuación es x = 10111 - 10001")
    if room_number == "6":
        if room_number not in rooms:
            print("""¡Madre mía! Hay un león tirado en el suelo mirándote fijamente. 
                Hay algo en la pared detrás del león, pero no puedes leerlo.""")
            items.append("león hambriento")
            rooms.append(room_number)
            lion = input("¿Quieres alejar al león de la pared? (si/no)")
            if lion == "si":
                if "carne cruda" not in items:
                    print("""Intentaste alejar al león con las manos desnudas.
                    El león se enfada un poco y te come.""")
                    inGame = False
                    lion_eat = True
                else:
                    print("""Tiras la carne a la esquina y el león salta tras ella. 
                        Hay un número 4 en la pared.""")
                    items.append("dígito número 4 detrás del león")
                    rooms.append(room_number)
            else:
                print("Quizás lo pruebes la próxima vez.")
        else:
            print("El león todavía te mira desde la pared.")
            lion = input("¿Quieres alejar al león de la pared? (si/no)")
            if lion == "si":
                if "carne cruda" not in items:
                    print("""Intentaste alejar al león con las manos desnudas. 
                        El león se enfada un poco y te come.""")
                    inGame = False
                    lion_eat = True
                else:
                    print("""Tiras la carne a la esquina y el león salta tras ella. 
                        Hay un número 4 en la pared.""")
                    items.append("dígito número 4 detrás del león")
                    rooms.append(room_number)
            else:
                print("Quizás lo pruebes la próxima vez.")
    if room_number == "7":
        if room_number not in rooms:
            print("Encuentras un hacha en el suelo. Al menos ya no tienes la mano vacía.")
            items.append("hacha en el suelo")
            rooms.append(room_number)
        else:
            print("Esta habitación está vacía ahora.")
    if room_number == "8":
        print("""Ves una pintura muy perturbadora en la pared. 
            Hay un edificio en llamas y dos payasos suben por una escalera hacia una ventana con un signo de interrogación. 
            Uno de ellos lleva un gato en la mano.""")
        if room_number not in rooms:
            items.append("pintura con payasos y gato")
            rooms.append(room_number)
    if room_number == "9":
        print("""Hay un papel en el suelo con un mensaje: de binario a decimal. 
            Debe ser una pista para otra habitación.""")
        if room_number not in rooms:
            items.append("mensaje en papel: de binario a decimal")
            rooms.append(room_number)
    if room_number == "10":
        print("""Esta es la habitación del mundo libre. 
            Verás otra puerta dentro con un medallón. 
            El medallón se desbloquea con un código de cuatro dígitos. 
            Esos dígitos deben estar por ahí. 
            Hay un mensaje junto a la puerta que dice que solo tienes tres intentos. 
            Después, la puerta quedará cerrada para siempre.""")
        if room_number not in rooms:
            items.append("puerta de escape")
            rooms.append(room_number)
        guess = input("¿Quieres adivinar ahora? (si/no)")
        if guess == "si":
            print("tienes ", chances, " intentos")
            code_tip = input("¿Cuál es tu código adivinado?\n")
            if code_tip == code_solution:
                inGame = False
                win = True
            else:
                print("La cerradura permanece quieta.")
                chances -= 1
                print("Te quedan", chances, "vidas")
                if chances == 0:
                    inGame = 0
        else:
            print("Tal vez la próxima vez.")
    if room_number == "11":
        print("Hay un payaso parado en el medio de la habitación, sosteniendo tres globos.")
        if room_number not in rooms:
            items.append("payaso con tres globos")
            rooms.append(room_number)
    if room_number == "12":
        print("Ves siete interruptores en la pared pero no hay lámparas en la habitación.")
        if room_number not in rooms:
            items.append("7 interruptores en la pared")
            rooms.append(room_number)
        print("""Puedes cambiar los interruptores escribiendo un número de 7 dígitos. 
            Escribe 1 para activar un interruptor y 0 para desactivarlo.""")
        switches_value = input("¿Cómo se activan los interruptores? Por ejemplo: 0000000 -> todos los interruptores están apagados\n")
        if len(switches_value) == 7:
            print("Espero que esto funcione.")
        else:
            print("Deberías probar con exactamente 7 números.")
    if room_number == "13":
        if room_number not in rooms:
            items.append("tabla de madera dañada")
            rooms.append(room_number)
        print("""Hay una tabla de madera en la pared.
            Está dañada y tiene un agujero. 
            Miras dentro y ves algo en el agujero.""")
        if "hacha en el suelo" in items:
            print("Usas el hacha para romper la madera y encuentras una caja dentro.")
            items.append("caja cerrada")
            rooms.append(room_number)
            if "llave" in items:
                print("""Abres la caja y ves que es una nevera pequeña con carne cruda.
                    Quizás alguien pueda usar eso.""")
                items.append("carne cruda")
                rooms.append(room_number)
        else:
            print("Probablemente podrías aplastar la madera con alguna herramienta fuerte.")
if lion_eat:
    print("GAME OVER")
if win:
    print("¡Felicidades, lo lograste!")
if chances == 0:
    print("""Intentaste abrir la puerta tres veces, pero no pudiste. 
        Ahora todo está oscuro; estás atrapado en la habitación para siempre. 
        GAME OVER""")


