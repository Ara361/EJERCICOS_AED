#Hace un programa que lea 5 numeros en un arreglo, los copie a otro
#arrerglo multiplicados por 2 y los muestre el 2do arreglo.

# Ejercicio 8
arreglo1 = []

print("Ingresa 5 números:")
for i in range(5):
    num = float(input(f"Número {i+1}: "))
    arreglo1.append(num)

# Copiamos multiplicando por 2
arreglo2 = [x * 2 for x in arreglo1]

print("\nArreglo original:", arreglo1)
print("Arreglo multiplicado por 2:", arreglo2)