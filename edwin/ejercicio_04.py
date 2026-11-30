"""
4. Clasificación de productos: 
Pide nombre, precio y categoría (tecnología, alimentos, ropa). Dependiendo de la 
categoría y precio, aplica diferentes tipos de impuestos y clasificaciones (lujo, básico, 
etc.).
"""

# Pedimos datos de un producto
nombre_p  = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio del producto: "))
categoria = input("Ingrese la categoria del producto: ") # tecnologia, ropa, alimentos

# Aplicamos impuestos y clasificaciones
# CATEGORIA: alimentos, con un impuesto del 5%
if categoria == "alimentos":
    if precio > 0 and precio <= 20.0:
        impuesto = precio * 0.05    
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Barato")
    
    elif (precio > 20.0) and (precio <= 60.0):
        impuesto = precio * 0.05
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Medio")
    
    elif precio > 60.0:
        impuesto = precio * 0.05
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Alto")

# CATEGORIA: ropa, con un impuesto del 16%
elif categoria == "ropa":
    if precio > 0 and precio <= 80.0:
        impuesto = precio * 0.16
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Economico")
    
    elif precio > 80.0:
        impuesto = precio * 0.16
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Caro")

# CATEGORIA: tecnologia, con un impuesto del 25%
elif categoria == "tecnologia":
    if precio > 0 and precio <= 250.0:
        impuesto = precio * 0.25
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Básico")
    
    elif precio >250.0:
        impuesto = precio * 0.25
        precio_final = precio + impuesto
        print("\nIMPUESTO =",impuesto)
        print("Precio Final =", precio_final)
        print("Clasificacion: Lujo")
        
else:
    print("\nCategoria no Existente.")