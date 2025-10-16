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
