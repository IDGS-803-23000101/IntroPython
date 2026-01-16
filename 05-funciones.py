import os

def funcion1():
    os.system("cls")
    print("IDGS803 - Desarrollo Web Profesional")
    
def funcion2(nombre):
    print("Hola ",nombre)
    
def funcion3(num1,num2):
    suma = num1 + num2
    return suma

def main():
    funcion1()
    funcion2("Roger")
    resultado = funcion3(2,3)
    print("El resultado de la suma es: ",resultado)


if __name__ == "__main__":
    print("Ejecutando el modulo 05")
    main()