'''
Suma condicional de múltiplos: 
Pide un número N y suma solo los múltiplos de 3 o 5 hasta N. Muestra la suma y los 
múltiplos encontrados. 
'''
n= int(input("Ingresa un número: "))
suma=0
multiplos=[]

for num in range(1, n+1):
    if num%3==0 or num%5==0:
        multiplos.append(num)
        suma+=num

print("La suma es: ", suma)
print("Los múltiplos: ", multiplos) 