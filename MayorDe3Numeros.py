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