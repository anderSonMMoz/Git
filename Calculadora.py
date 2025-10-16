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