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




