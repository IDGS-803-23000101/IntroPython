a = int(input("Ingresa el número a repetir: "))
b = int(input("Ingresa cuántas veces se repite: "))

tem = ""
suma_total = 0
contador = 0  

while contador < b:
    tem += str(a)
    suma_total += a
    
    if contador < b - 1:
        tem += "+"
        
    contador += 1 

print(f"{tem}={suma_total}")