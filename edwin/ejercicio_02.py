"""
2. Validación de acceso: 
Solicita usuario, contraseña y rol (admin, editor, visitante). Verifica si las credenciales 
son válidas y muestra los permisos disponibles según el rol. Usa múltiples condicionales 
y lógica anidada
"""

# Defino las credenciales
user = "reyes2026"
password = "123reyes"

# Solicitando Datos
usuario = input("Ingresa tu usuario: ")
contraseña = input("Ingresa tu contraseña: ")
rol = input("Ingresa tu rol: ") # admin, editor o visitante.

# Verificamos credenciales válidas
if usuario == user and contraseña != password:
    print("¡Credenciales Invalidas!")
elif usuario != user:
    print("¡Credenciales Invalidas!")
elif usuario == user and contraseña == password:
    print("¡Credenciales Válidas!")
    
    # Mostramos en pantalla el Rol
    print("\nROL: ", rol.upper()) # AltGr + '?' -> para obtener el slash invertido 
    # funcion 'upper()' -> convierte un string en mayusculas.
    
    # Mostramos permisos disponibles segun ROL
    if rol == "visitante":
        print("PERMISO: Solo lectura")
    elif rol == "editor":
        print("PERMISOS: Leer, crear, editar y publicar contenido.")
    elif rol == "admin":
        print("PERMISOS: Control total del sistema.")
    else:
        print("Rol no existente.")