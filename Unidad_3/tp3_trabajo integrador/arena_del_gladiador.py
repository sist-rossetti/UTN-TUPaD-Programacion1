print("============================")
print("  BIENVENIDO A LA ARENA   ")
print("============================")
print("")

# pido el nombre
gladiador = input("Nombre del Gladiador: ")

# valido que sea solo letras
while not gladiador.isalpha():
    print("Error: Solo se permiten letras.")
    gladiador = input("Nombre del Gladiador: ")

print("")
print(f"Muy bien, tu gladiador se llama {gladiador}")
print("")

# variables del jugador
hp_jugador = 100
pociones = 3
ataque_base = 15

# variables del enemigo
hp_enemigo = 100
ataque_enemigo = 12

print("=== INICIO DEL COMBATE ===")
print("")

# ciclo principal, el juego sigue mientras los dos tengan vida
while hp_jugador > 0 and hp_enemigo > 0:

    # muestro el estado actual
    print("------------------------------")
    print(f"{gladiador} - HP: {hp_jugador}")
    print(f"Enemigo - HP: {hp_enemigo}")
    print(f"Pociones disponibles: {pociones}")
    print("------------------------------")
    print("")

    # muestro el menu
    print("Elige tu accion:")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")
    print("")

    # pido la opcion
    accion = input("Opcion: ")

    # valido que sea numero
    while not accion.isdigit():
        print("Error: Ingrese un numero valido.")
        accion = input("Opcion: ")

    # valido que sea 1, 2 o 3
    while accion != "1" and accion != "2" and accion != "3":
        print("Error: Solo podes elegir 1, 2 o 3.")
        accion = input("Opcion: ")

    print("")

    # accion 1 - ataque pesado
    if accion == "1":

        # si el enemigo tiene menos de 20 de vida es golpe critico
        if hp_enemigo < 20:
            golpe = ataque_base * 1.5
            print("¡¡GOLPE CRITICO!!")
            print("El enemigo esta muy debil y recibe mas daño.")
        else:
            golpe = ataque_base
            print(f"{gladiador} usa Ataque Pesado!")

        # le resto la vida al enemigo
        hp_enemigo = hp_enemigo - golpe
        print(f"Le hiciste {golpe} puntos de daño al enemigo.")
        print(f"Vida del enemigo ahora: {hp_enemigo}")

    # accion 2 - rafaga veloz
    elif accion == "2":

        print(f"{gladiador} lanza una rafaga de golpes rapidos!")
        print("")

        # uso un for de 3 golpes como pide la consigna
        for g in range(3):
            hp_enemigo = hp_enemigo - 5
            print(f"  Golpe {g + 1} - conectado por 5 de daño.")
            print(f"  Vida del enemigo: {hp_enemigo}")

        print("")
        print("Rafaga terminada. Total de daño: 15 puntos.")

    # accion 3 - curar
    elif accion == "3":

        # verifico si tiene pociones
        if pociones > 0:
            hp_jugador = hp_jugador + 30
            pociones = pociones - 1
            print(f"{gladiador} usa una pocion de vida!")
            print(f"Recuperaste 30 puntos de vida.")
            print(f"Tu vida ahora es: {hp_jugador}")
            print(f"Pociones restantes: {pociones}")
        else:
            print("No te quedan pociones.")
            print("Perdes el turno.")

    print("")

    # turno del enemigo, solo ataca si sigue vivo
    if hp_enemigo > 0:
        print("--- Turno del Enemigo ---")
        print("El enemigo te ataca!")
        hp_jugador = hp_jugador - ataque_enemigo
        print(f"Te hizo {ataque_enemigo} puntos de daño.")
        print(f"Tu vida ahora es: {hp_jugador}")
        print("")

    # verifico si el jugador murio dentro del turno
    if hp_jugador <= 0:
        print("Tu vida llego a 0...")
        print("")

    # verifico si el enemigo murio dentro del turno
    if hp_enemigo <= 0:
        print("La vida del enemigo llego a 0!")
        print("")

    # si los dos siguen vivos aviso que empieza el siguiente turno
    if hp_jugador > 0 and hp_enemigo > 0:
        print("=== NUEVO TURNO ===")
        print("")

# resultado final
print("============================")
print("      FIN DEL COMBATE       ")
print("============================")
print("")

if hp_jugador > 0:
    print(f"¡VICTORIA! {gladiador} ha ganado la batalla.")
    print(f"El enemigo fue derrotado con {hp_jugador} puntos de vida restantes.")
else:
    print(f"DERROTA. Has caido en combate.")
    print(f"El enemigo sobrevivio con {hp_enemigo} puntos de vida.")

print("")
print("Gracias por jugar.")