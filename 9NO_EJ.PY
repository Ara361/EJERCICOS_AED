#Ejercicio 9
#Calcular la media de las estaturas de una clase. Deducir cuántos son más altos que la media y cuántos son más bajos que dicha media.

# Ejercicio 9
n = int(input("¿Cuántos alumnos hay en la clase?: "))

estaturas = []
for i in range(n):
    estatura = float(input(f"Estatura del alumno {i+1} (en metros, ej. 1.75): "))
    estaturas.append(estatura)

# Calcular la media
media = sum(estaturas) / len(estaturas)

mas_altos = 0
mas_bajos = 0

for est in estaturas:
    if est > media:
        mas_altos += 1
    elif est < media:
        mas_bajos += 1

print(f"\nLa media de estatura es: {media:.2f} m")
print(f"Alumnos más altos que la media: {mas_altos}")
print(f"Alumnos más bajos que la media: {mas_bajos}")