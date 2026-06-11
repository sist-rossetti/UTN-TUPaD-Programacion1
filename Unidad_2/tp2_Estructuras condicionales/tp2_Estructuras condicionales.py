## TP Estructuras condicionales - PROGRAMACIÓN I

print("1) Escribir un programa que solicite la edad del usuario.\n Si el usuario es mayor de 18 años, deberá mostrar un mensaje en pantalla que diga “Es mayor de edad”. ")

edad = int(input("Ingrese su edad: "))
if edad > 18:
    print("Es mayor de edad.")
    
    
#-------------------------------------------------

print("2) Escribir un programa que solicite su nota al usuario. Si la nota es mayor o igual a 6, deberá mostrar por pantalla un mensaje que diga “Aprobado”; en caso contrario deberá mostrar el mensaje “Desaprobado”.")

nota = float(input("Ingrese su nota: "))
if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")
    
 
#-------------------------------------------------

print("3) Escribir un programa que permita ingresar solo números pares. Si el usuario ingresa un número par, imprimir por en pantalla el mensaje Ha ingresado un número par; en caso contrario, imprimir por pantalla Por favor, ingrese un número par.")

numero = int(input("Ingrese un número: "))
if numero % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")


#-------------------------------------------------

print("4) Escribir un programa que solicite al usuario su edad e imprima por pantalla a cuál de las siguientes categorías pertenece:\n• Niño/a: menor de 12 años.\n• Adolescente: mayor o igual que 12 años y menor que 18 años.\n• Adulto/a joven: mayor o igual que 18 años y menor que 30 años.\n• Adulto/a: mayor o igual que 30 años. ")

edad = int(input("Por favor, ingresa tu edad: "))
if edad < 12:
    print("Categoría: Niño/a")
elif edad >= 12 and edad < 18:
    print("Categoría: Adolescente")
elif edad >= 18 and edad < 30:
    print("Categoría: Adulto/a joven")
else:
    print("Categoría: Adulto/a")
    
    
#--------------------------------------------------

print("5) Escribir un programa que permita introducir contraseñas de entre 8 y 14 caracteres (incluyendo 8 y 14). Si el usuario ingresa una contraseña de longitud adecuada, imprimir por en pantalla el mensaje Ha ingresado una contraseña correcta; en caso contrario, imprimir porpantalla Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

contraseña = input("Ingrese su nueva contraseña: ")
largo = len(contraseña)
if largo >= 8 and largo <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")
    
    
#--------------------------------------------------

print("6) Escribir un programa que solicite al usuario el consumo mensual de energía eléctrica en kilovatios (kWh) e indique la categoría del consumo")

consumo = float(input("Ingrese su consumo mensual en kWh: "))
if consumo < 150:
    categoria = "Consumo bajo"
elif 150 <= consumo <= 300:
    categoria = "Consumo medio"
else:
    categoria = "Consumo alto"
print(f"Categoría: {categoria}")

if consumo > 500:
    print("Considere medidas de ahorro energético")


#---------------------------------------------------

print("7) Escribir un programa que solicite una frase o palabra al usuario. Si el string ingresado termina con vocal, añadir un signo de exclamación al final e imprimir el string resultante por pantalla; en caso contrario, dejar el string tal cual lo ingresó el usuario e imprimirlo por pantalla. ")

palabra = input("Ingrese una frase o palabra: ")
if palabra[-1] == "a" or palabra[-1] == "e" or palabra[-1] == "i" or palabra[-1] == "o" or palabra[-1] == "u":
    print(palabra + "!")
elif palabra[-1] == "A" or palabra[-1] == "E" or palabra[-1] == "I" or palabra[-1] == "O" or palabra[-1] == "U":
    print(palabra + "!")
else:
    print(palabra)
    

#----------------------------------------------------

print("8) Escribir un programa que solicite al usuario que ingrese su nombre y el número 1, 2 o 3 dependiendo de la opción que desee.El programa debe transformar el nombre ingresado de acuerdo con la opción seleccionada por el usuario e imprimir el resultado por pantalla.")

nombre = input("Ingrese su nombre: ")
opcion = input("Ingrese una opción (1 para MAYÚSCULAS, 2 para minúsculas, 3 para Primera letra en mayúscula): ")
if opcion == "1":
    resultado = nombre.upper()  
elif opcion == "2":
    resultado = nombre.lower() 
elif opcion == "3":
    resultado = nombre.title() 
else:
    resultado = "Opción no válida"
print(resultado)


#-----------------------------------------------------

print("9) Escribir un programa que pida al usuario la magnitud de un terremoto, clasifique la magnitud en una de las siguientes categorías según la escala de Richter e imprima el resultado por pantalla")

magnitud = float(input("Ingrese la magnitud del terremoto: "))
if magnitud < 3:
    print("Muy leve (imperceptible)")
elif magnitud >= 3 and magnitud < 4:
    print("Leve (ligeramente perceptible)")
elif magnitud >= 4 and magnitud < 5:
    print("Moderado (sentido por personas, pero generalmente no causa daños)")
elif magnitud >= 5 and magnitud < 6:
    print("Fuerte (puede causar daños en estructuras débiles)")
elif magnitud >= 6 and magnitud < 7:
    print("Muy Fuerte (puede causar daños significativos)")
elif magnitud >= 7:
    print("Extremo (puede causar graves daños a gran escala)")
    
#-------------------------------------------------------

print("10) Escribir un programa que pregunte al usuario en cuál hemisferio se encuentra (N/S), qué mes del año es y qué día es. El programa deberá utilizar esa información para imprimir por pantalla si el usuario se encuentra en otoño, invierno, primavera o verano.")

hemisferio = input("¿En qué hemisferio se encuentra? (N/S): ")
mes = int(input("¿Qué mes del año es? (1-12): "))
dia = int(input("¿Qué día es?: "))

estacion_resultado = ""

if (mes == 12 and dia >= 21) or (mes == 1) or (mes == 2) or (mes == 3 and dia <= 20):
    if hemisferio == "S":
        estacion_resultado = "verano"
    else:
        estacion_resultado = "invierno"
elif (mes == 3 and dia >= 21) or (mes == 4) or (mes == 5) or (mes == 6 and dia <= 20):
    if hemisferio == "S":
        estacion_resultado = "otoño"
    else:
        estacion_resultado = "primavera"
elif (mes == 6 and dia >= 21) or (mes == 7) or (mes == 8) or (mes == 9 and dia <= 20):
    if hemisferio == "S":
        estacion_resultado = "invierno"
    else:
        estacion_resultado = "verano"
elif (mes == 9 and dia >= 21) or (mes == 10) or (mes == 11) or (mes == 12 and dia <= 20):
    if hemisferio == "S":
        estacion_resultado = "primavera"
    else:
        estacion_resultado = "otoño"
print(f"Usted se encuentra en {estacion_resultado}")