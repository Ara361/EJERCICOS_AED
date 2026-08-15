#Escribe un programa que defina un vector de números y calcule si existe algún número en el vector cuyo valor equivale a la suma del resto de números del vector.
# Ejercicio 6
# Propiedad matemática: Si un elemento equivale a la suma del resto, 
# ese elemento debe ser exactamente igual a (Suma Total del vector / 2).

vector = [1, 3, 10, 2, 4]  # En este caso 10 = 1 + 3 + 2 + 4

suma_total = sum(vector)
encontrado = False

for num in vector:
    if num == (suma_total - num):
        print(f"El número {num} equivale a la suma de los demás elementos.")
        encontrado = True
        break

if not encontrado:
    print("No existe ningún número que sea igual a la suma de los demás.")