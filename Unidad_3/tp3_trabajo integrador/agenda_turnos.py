
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    operador = input("Nombre del operador: ")
    if operador.isalpha() and len(operador) > 0:
        break
    else:
        print("Error: ingrese solo letras.")
print(f"\n¡Bienvenido/a {operador}!\n")

# Sacar turno
while True:
    print("1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")
    
    opcion = input("\nOpción: ")
    if not opcion.isdigit():
        print("Error: ingrese un número válido.\n")
        continue
    
    opcion = int(opcion)
    
    if opcion < 1 or opcion > 5:
        print("Error: opción fuera de rango.\n")
        continue

    if opcion == 1:
        print("\n--- RESERVAR TURNO ---")
        
        while True:
            dia_str = input("¿Qué día reservará turno? (1 = Lunes, 2 = Martes): ")
            if dia_str.isdigit() and (dia_str == "1" or dia_str == "2"):
                dia = int(dia_str)
                break
            else:
                print("Error: ingrese 1 o 2.")
        while True:
            paciente = input("Nombre del paciente: ")
            if paciente.isalpha() and len(paciente) > 0:
                break
            else:
                print("Error: ingrese solo letras.")
        
        if dia == 1:
            if lunes1 == paciente or lunes2 == paciente or lunes3 == paciente or lunes4 == paciente:
                print(f"Error: {paciente} ya tiene turno el lunes.\n")
            else:
                if lunes1 == "":
                    lunes1 = paciente
                    print(f"✓ {paciente} reservado en Lunes - Turno 1\n")
                elif lunes2 == "":
                    lunes2 = paciente
                    print(f"✓ {paciente} reservado en Lunes - Turno 2\n")
                elif lunes3 == "":
                    lunes3 = paciente
                    print(f"✓ {paciente} reservado en Lunes - Turno 3\n")
                elif lunes4 == "":
                    lunes4 = paciente
                    print(f"✓ {paciente} reservado en Lunes - Turno 4\n")
                else:
                    print("Error: No hay lugares disponibles el lunes.\n")
        
        elif dia == 2:
            if martes1 == paciente or martes2 == paciente or martes3 == paciente:
                print(f"Error: {paciente} ya tiene turno el martes.\n")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print(f"✓ {paciente} reservado en Martes - Turno 1\n")
                elif martes2 == "":
                    martes2 = paciente
                    print(f"✓ {paciente} reservado en Martes - Turno 2\n")
                elif martes3 == "":
                    martes3 = paciente
                    print(f"✓ {paciente} reservado en Martes - Turno 3\n")
                else:
                    print("Error: No hay lugares disponibles el martes.\n")
    
    # Cancelar turno 
    elif opcion == 2:
        print("\n--- CANCELAR TURNO ---")
        
        while True:
            dia_str = input("¿Qué día tenía turno? (1=Lunes, 2=Martes): ")
            if dia_str.isdigit() and (dia_str == "1" or dia_str == "2"):
                dia = int(dia_str)
                break
            else:
                print("Error: ingrese 1 o 2.")
        
        while True:
            paciente = input("Nombre del paciente: ")
            if paciente.isalpha() and len(paciente) > 0:
                break
            else:
                print("Error: ingrese solo letras.")
        
        if dia == 1:
            if lunes1 == paciente:
                lunes1 = ""
                print(f"✓ {paciente} cancelado de Lunes - Turno 1\n")
            elif lunes2 == paciente:
                lunes2 = ""
                print(f"✓ {paciente} cancelado de Lunes - Turno 2\n")
            elif lunes3 == paciente:
                lunes3 = ""
                print(f"✓ {paciente} cancelado de Lunes - Turno 3\n")
            elif lunes4 == paciente:
                lunes4 = ""
                print(f"✓ {paciente} cancelado de Lunes - Turno 4\n")
            else:
                print(f"Error: {paciente} no tiene turno el lunes.\n")
        
        elif dia == 2:
            if martes1 == paciente:
                martes1 = ""
                print(f"✓ {paciente} cancelado de Martes - Turno 1\n")
            elif martes2 == paciente:
                martes2 = ""
                print(f"✓ {paciente} cancelado de Martes - Turno 2\n")
            elif martes3 == paciente:
                martes3 = ""
                print(f"✓ {paciente} cancelado de Martes - Turno 3\n")
            else:
                print(f"Error: {paciente} no tiene turno el martes.\n")
    
    # Ver agenda del día
    elif opcion == 3:
        print("\n--- VER AGENDA ---")
        
        while True:
            dia_str = input("¿Qué día quiere ver? (1=Lunes, 2=Martes): ")
            if dia_str.isdigit() and (dia_str == "1" or dia_str == "2"):
                dia = int(dia_str)
                break
            else:
                print("Error: ingrese 1 o 2.")
        
        if dia == 1:
            print("\nAgenda del Lunes:")
            turnos = [lunes1, lunes2, lunes3, lunes4]
            for i in range(4):
                if turnos[i] == "":
                    print(f"  Turno {i+1}: (libre)")
                else:
                    print(f"  Turno {i+1}: {turnos[i]}")
            print()
        
        elif dia == 2:
            print("\nAgenda del Martes:")
            turnos = [martes1, martes2, martes3]
            for i in range(3):
                if turnos[i] == "":
                    print(f"  Turno {i+1}: (libre)")
                else:
                    print(f"  Turno {i+1}: {turnos[i]}")
            print()
    
    elif opcion == 4:
        print("\n--- RESUMEN GENERAL ---")
        
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        disponibles_lunes = 4 - ocupados_lunes
        
        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1
        disponibles_martes = 3 - ocupados_martes
        
        print(f"\nLunes: {ocupados_lunes} ocupados, {disponibles_lunes} disponibles")
        print(f"Martes: {ocupados_martes} ocupados, {disponibles_martes} disponibles")
        
        if ocupados_lunes > ocupados_martes:
            print(f"\nDía con más turnos: Lunes ({ocupados_lunes} turnos)\n")
        elif ocupados_martes > ocupados_lunes:
            print(f"\nDía con más turnos: Martes ({ocupados_martes} turnos)\n")
        else:
            print(f"\nEmpate: ambos días tienen {ocupados_lunes} turnos\n")

    #salir
    elif opcion == 5:
        print("¡Hasta luego!")
        break