# Ingreso del agente
agente = input("Elegí un nombre para tu agente: ")
while not agente.isalpha():
    print("Nombre inválido, solo letras.")
    agente = input("Elegí un nombre para tu agente: ")

# Variables del juego
energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha = 0

print(f"\nBienvenido agente {agente}. Tenés que abrir 3 cerraduras.")

while energia > 0 and tiempo > 0 and cerraduras < 3 and not alarma:

    if alarma and tiempo <= 3:
        print("Sistema bloqueado. La alarma cortó el acceso.")
        break

    print(f"Energía: {energia}  |  Tiempo restante: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras}/3")
    print(f"Código acumulado: {codigo}  |  Alarma: {alarma}")
    
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    op = input("Elegí una acción: ")
    while not op.isdigit():
        print("Tenés que ingresar un número.")
        op = input("Elegí una acción: ")
    while op != "1" and op != "2" and op != "3":
        print("Solo podés elegir 1, 2 o 3.")
        op = input("Elegí una acción: ")

    if op == "1":
        energia = energia - 20
        tiempo = tiempo - 2
        racha = racha + 1

        if racha == 3:
            alarma = True
            print("Forzaste demasiadas veces seguidas. La cerradura se trabó y sonó la alarma.")

        elif energia < 40:
            print("Tu energía está muy baja, hay riesgo de activar la alarma.")
            num = input("Elegí un número entre 1 y 3: ")
            while not num.isdigit():
                print("Ingresá un número.")
                num = input("Elegí un número entre 1 y 3: ")
            while num != "1" and num != "2" and num != "3":
                print("Tiene que ser 1, 2 o 3.")
                num = input("Elegí un número entre 1 y 3: ")
            if num == "3":
                alarma = True
                print("Mala elección. Se activó la alarma.")
            else:
                cerraduras = cerraduras + 1
                print(f"Cerradura forzada. Llevas {cerraduras} de 3.")

        else:
            cerraduras = cerraduras + 1
            print(f"Cerradura forzada con éxito. Llevas {cerraduras} de 3.")

    elif op == "2":
        energia = energia - 10
        tiempo = tiempo - 3
        racha = 0
        print("Iniciando hackeo del panel...")

        for i in range(1, 5):
            codigo = codigo + "A"
            print(f"  Paso {i} completado - Código actual: {codigo}")

        if len(codigo) >= 8 and cerraduras < 3:
            cerraduras = cerraduras + 1
            print(f"Panel hackeado. Cerradura abierta automáticamente. Llevas {cerraduras} de 3.")

    elif op == "3":
        racha = 0
        energia = energia + 15
        if energia > 100:
            energia = 100
        tiempo = tiempo - 1

        if alarma:
            energia = energia - 10
            print("La alarma sigue activa, perdés 10 de energía.")

        print(f"Descansaste un momento. Energía: {energia}")

if cerraduras == 3:
    print(f"VICTORIA - Agente {agente} abrió la bóveda.")
elif alarma and tiempo <= 3:
    print("DERROTA - El sistema quedó bloqueado por la alarma.")
elif energia <= 0:
    print("DERROTA - Te quedaste sin energía.")
else:
    print("DERROTA - Se acabó el tiempo.")
