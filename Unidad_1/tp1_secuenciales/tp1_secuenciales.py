# 1) Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”.
 
print("Hola Mundo!")

#------------------------

# 2) Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando el nombre ingresado.

nombre = input("Hola! Por favor ingresá tu nombre: ")
print(f"¡Hola {nombre}!")

#------------------------

# 3) Crear un programa que pida al usuario su nombre, apellido, edad y lugar de residencia e imprima por pantalla una oración con los datos ingresados.

nombre = input("Por favor, ingrese su nombre: ")
apellido = input("Por favor, ingrese su apellido: ")
edad = input("Por favor, ingrese su edad: ")
residencia = input("Por último, ingrese su lugar de residencia: ")

print(f"¡Hola! Soy {nombre} {apellido}, tengo {edad} y vivo en {residencia}.")

#------------------------

# 4) Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y su perímetro.

import math

radio = float(input("Por favor, ingrese el radio del círculo: "))
area = math.pi * (radio ** 2)
perimetro = 2 * math.pi * radio

print(f"El área es: {radio}")
print(f"El perímetro es: {perimetro}")

#------------------------

# 5) Crear un programa que pida al usuario una cantidad de segundos e imprima por pantalla a cuántas horas equivale.

segundos = float(input("Ingresa la cantidad de segundos: "))
horas = segundos / 3600
print(f"Eso equivale a {horas} horas.")

#------------------------

# 6) Crear un programa que pida al usuario un número e imprima por pantalla la tabla de multiplicar de dicho número.

numero = int(input("Ingresa un número para multiplicar: "))
print(f"Tabla del {numero}:")
print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")
print(f"{numero} x 10 = {numero * 10}")

#------------------------

# 7) Crear un programa que pida al usuario dos números enteros distintos del 0 y muestre por pantalla el resultado de sumarlos, dividirlos, multiplicarlos y restarlos.

numero1 = int(input("Ingrese el primer número (distinto de 0): "))
numero2 = int(input("Ingrese el segundo número (distinto de 0): "))
suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2
division = numero1 / numero2
print(f"Suma: {suma}\nResta: {resta}\nMultiplicación: {multiplicacion}\nDivisión: {division}")

#------------------------

# 8) Crear un programa que pida al usuario su altura y su peso e imprima por pantalla su índice de masa corporal.

peso = float(input("Ingrese su peso (kg): "))
altura = float(input("Ingrese su altura (m): "))
imc = peso / (altura ** 2)
print(f"Resultado del IMC: {imc:.2f}")


#------------------------

# 9) Crear un programa que pida al usuario una temperatura en grados Celsius e imprima por pantalla su equivalente en grados Fahrenheit.

celsius = float(input("Ingrese temperatura en Grados Celsius: "))
fahrenheit = (9 / 5) * celsius + 32
print(f"Esto equivale a: {fahrenheit} °F")


#------------------------

# 10) Crear un programa que pida al usuario 3 números e imprima por pantalla el promedio de dichos números.

n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))
n3 = float(input("Ingrese el tercer número: "))
resultado = (n1 + n2 + n3) / 3
print(f"El promedio de los 3 números es: {resultado}")
