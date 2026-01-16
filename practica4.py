"""
pedir al usuario que ingrese 20 numeros repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor
tambien nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos enttre pares e impares


"""

numeros = []

print("Ingresa 20 numeros ya sea repetidos o no repetidos")

for i in range(20):
    num = int(input(f"Ingresa el número {i+1}: "))
    numeros.append(num)

numeros.sort()

pares = []
impares = []

conteo = {}

for n in numeros:
    # --- Lógica de Repetidos (Diccionario) ---
    if n in conteo:
        conteo[n] += 1
    else:
        conteo[n] = 1
    if n % 2 == 0:
      
        if n not in pares:
            pares.append(n)
    else:
        if n not in impares:
            impares.append(n)
print("-" * 30)
print(f"Lista ordenada: {numeros}")
print("-" * 30)

print("Análisis de repetidos:")
hay_repetidos = False
for numero, cantidad in conteo.items():
    if cantidad > 1:
        print(f" -> El número {numero} se repite {cantidad} veces.")
        hay_repetidos = True

print("-" * 30)
print(f"Números Pares: {pares}")
print(f"Números Impares: {impares}")

