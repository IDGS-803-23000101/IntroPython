"""
    pedir un numero al usuario
    mostrar la tabla de multiplicar
"""


numero = int(input("Ingresa el número para ver su tabla de multiplicar: "))

print(f"--- Tabla del {numero} ---")


for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")