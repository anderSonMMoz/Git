#​Calculadora de Numeros: Crea un programa que permita realizar diversas
#  operaciones con dos numero que se introducen por el teclado.
# Multiplicado, división, suma, resta, modulo o resto, raiz cuadrada y potencia
import math

print( "-"*50)
print("Calculadora")
print( "-"*50)

opc = input("Ingrese la operacion que desea realizar  \n 1. Suma \n 2. Resta \n 3. Multiplicado \n 4. División \n 5. Modulo o resto \n 6. Potencia \n 7. Raiz cuadrada \n Ingrese el numero de la operacion que desea realizar: ")

if opc in ('1', '2', '3', '4', '5', '6' , '7'):
    if opc == '7':
        num = float(input("Ingrese el numero para calcular la raiz cuadrada: "))
        print(f"La raiz cuadrada de {num} es {math.sqrt(num)}")
    else:
        num1 = float(input("Ingrese el primer numero: "))
        num2 = float(input("Ingrese el segundo numero: "))
        
        if opc == '1':
            print(f"{num1} mas {num2} = {num1 + num2}")
        elif opc == '2':
            print(f"{num1} menos {num2} = {num1 - num2}")
        elif opc == '3':
            print(f"{num1} multiplicado por {num2} = {num1 * num2}")
        elif opc == '4':
            if num2 != 0:
                print(f"{num1} dividido por {num2} = {num1 / num2}")
            else:
                print("Error: Division por cero no es permitida.")
        elif opc == '5':
            print(f"{num1} modulo {num2} = {num1 % num2}")
        elif opc == '6':
            print(f"{num1} potenciado por {num2} = {num1 ** num2}")



'''
======================================================================
'''

#Tabla de multiplicar hasta N: Pide un numero por teclado y luego pide el
#limite de la tabla. Crea la tabla de multiplicar desde 1 hasta N para el
#numero en cuestión.
print("-"*50)
print("Tabla de multiplicar")
print("-"*50)
Numero = int(input("Ingrese el numero de la tabla: "))
Tabla = int(input("Ingrese hasta que numero quiere la tabla: "))
for i in range(1, Tabla +1):
  Resultado = Numero * i
  print(f"{Numero} x {i} = {Resultado}")  
  print("-"*50)

'''
======================================================================
'''
#Validation de contraseña: Crea un programa que permita validar una contraseña 
# para ingresar a un área protegida. Pide el nombre del usuario y una contraseña,
#  si es válida, muestra el mensaje: Bienvenido + NombreUsuario.
print("-"*50)
print("Validacion de Contraseña")
print("-"*50)
print("Primero registre su usuario y contraseña")
RegistroUsuario = input("Ingrese su nombre de usuario: ")
RegistroContraseña = input("Ingrese su contraseña: ")
print("-"*50)
print("Ahora inicie sesión")

Usuario = input("Ingrese su nombre de usuario: ")
Contraseña = input("Ingrese su contraseña: ")
if Usuario == RegistroUsuario and Contraseña == RegistroContraseña:
    print("Bienvenido "  + Usuario)
else:
    print("Usuario o contraseña incorrecta")
print("-"*50)

'''
======================================================================
'''

#El mayor de 3 numeros: Programa para validar cual es el numero mayor entre 3 números.
print("-"*50)
print("Mayor de 3 numeros")
print("-"*50)
num1 = float(input("Ingrese el primer numero: "))
num2 = float(input("Ingrese el segundo numero: "))
num3 = float(input("Ingrese el tercer numero: "))
if num1 >= num2 and num1 >= num3:
    mayor = num1
elif num2 >= num1 and num2 >= num3:
    mayor = num2
else:
    mayor = num3
print(f"El numero mayor es: {mayor}")
print("-"*50)

'''
======================================================================
'''

#Calculadora de Temperatura: Crea un programa que pida un valor
#en grados Farenheit y lo convierta a Celsius, y otra opción que 
#pida Celsius y lo convierta a Fahrenheit
print("-"*50)
print("Calculadora de Temperatura")
print("-"*50)
opc = input("Ingrese la operacion que desea realizar  \n 1. Convertir Farenheit a Celsius \n 2. Convertir Celsius a Farenheit \n Ingrese el numero de la operacion que desea realizar: ")
if opc in ('1', '2'):
    if opc == '1':
        Farenheit = float(input("Ingrese la temperatura en Farenheit: "))
        Celsius = (Farenheit - 32) * 5/9
        print(f"{Farenheit} grados Farenheit son {Celsius:.2f} grados Celsius")
    elif opc == '2':
        Celsius = float(input("Ingrese la temperatura en Celsius: "))
        Farenheit = (Celsius * 9/5) + 32
        print(f"{Celsius} grados Celsius son {Farenheit:.2f} grados Farenheit")
print("-"*50)


'''
======================================================================
'''



