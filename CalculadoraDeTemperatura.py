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
