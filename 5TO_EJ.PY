#Desarrolle un programa que lea de la entrada estándar un vector de enteros y determine el mayor elemento del vector.
# Ejercicio 5
n = int(input("¿Cuántos elementos tendrá el vector?: "))

vector = []
for i in range(n):
    num = int(input(f"Elemento [{i}]: "))
    vector.append(num)

# Asumimos que el primer elemento es el mayor inicialmente
mayor = vector[0]

for num in vector:
    if num > mayor:
        mayor = num

print("El vector es:", vector)
print("El mayor elemento del vector es:", mayor)
# Nota: También se puede obtener con max(vector)