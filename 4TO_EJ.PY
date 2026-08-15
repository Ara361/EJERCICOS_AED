#Escribe un programa que defina un vector de números y muestre en la salida estándar el vector en orden inverso —del último al primer elemento.# Ejercicio 4
vector = [10, 20, 30, 40, 50, 60]

print("Vector original:", vector)
print("Vector en orden inverso:")

# Recorremos desde el último índice hasta el primero
for i in range(len(vector) - 1, -1, -1):
    print(vector[i], end=" ")
print()

# Otra forma muy usada en Python: vector[::-1] o reversed(vector)