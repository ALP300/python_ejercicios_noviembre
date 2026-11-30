"""
3. Verificación de año bisiesto y edad legal: 
Pide el año de nacimiento y determina si es bisiesto. Luego calcula la edad del usuario 
y verifica si es mayor de edad (18+). 
"""

anio_n = int(input("Ingresa tu año de nacimiento: "))

# Determinamos si el año es bisiesto
if (anio_n % 4 == 0 and anio_n % 100 != 0) or anio_n % 400 == 0:
    print("¡Año Bisiesto!")
else:
    print("¡Año No Bisiesto!")
    
# Calculamos su edad
edad = 2026 - anio_n
print("\nEdad: ", edad)

# verificamos si es mayor de edad
if edad >= 18:
    print("Es Mayor de edad.")
else:
    print("Es Menor de edad.")