
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso_permitido = False

print("=== ACCESO AL CAMPUS ===\n")

while acceso_permitido == False and intentos < 3:
    intentos = intentos + 1
    print(f"Te quedan {intentos}/3 intentos")
    print("\nUsuario: ", end="")
    usuario = input()
    
    print("Clave: ", end="")
    clave = input()
    
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso_permitido = True
        print("Acceso concedido.\n")
    else:
        print("Error: credenciales inválidas.\n")

# Si se terminan los 3 intentos, la cuenta se bloquea y sale.
if acceso_permitido == False:
    print("Cuenta bloqueada")
    exit()

while True:
    print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.\n")
        continue
    
    opcion = int(opcion)
    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.\n")
        continue

    if opcion == 1:
        print("Inscripto\n")
    elif opcion == 2:
        # Cambiar clave
        while True:
            nueva_clave = input("Nueva clave: ")
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.\n")
            else:
                confirmacion = input("Confirmar clave: ")
                if nueva_clave == confirmacion:
                    clave_correcta = nueva_clave
                    print("Clave actualizada.\n")
                    break
                else:
                    print("Error: las claves no coinciden.\n")
    elif opcion == 3:
        print("¡Ningún sueño es demasiado grande y ningún soñador demasiado pequeño! - (Ratatouille)\n")
    elif opcion == 4:
        print("Hasta luego!")
        break