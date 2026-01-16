"""
    realizar un programa que nos permita realizar las operaciones basicas
    +,-,*,/ utilizando una funcion para cada operacion y pedir los dos
    parametros, lo que se visualizara será el menú
    1. Suma,
    2. Resta,
    3. Multiplicar,
    4. Dividir,
    5. Salir
    OPCION:
    Luego de realizar la operacion se debe mostrar el resultado y regressar al menu
"""
import os


def limpiar_pantalla():
        os.system('cls')

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b

def main():
    wh = True
    
    while wh:
        limpiar_pantalla()
        print("Escoga una operacion a realizar")
        print("1. Suma \n2. Resta \n3. Multiplicar \n4. Dividir \n5. Salir")
        
        try:
            opc = int(input("\nOPCION: "))

            if opc == 5:
                print("\n¡Adiós!")
                wh = False
                break

            if 1 <= opc <= 4:
                limpiar_pantalla()
                print(f"--- Operación seleccionada: {opc} ---")
                
                a = float(input("Ingresa el primer numero: "))
                b = float(input("Ingresa el segundo numero: "))

                if opc == 1:
                    print(f"\nResultado de la Suma: {suma(a, b)}")
                elif opc == 2:
                    print(f"\nResultado de la Resta: {resta(a, b)}")
                elif opc == 3:
                    print(f"\nResultado de la Multiplicación: {multiplicacion(a, b)}")
                elif opc == 4:
                    print(f"\nResultado de la División: {division(a, b)}")
                
                input("\nPresiona ENTER para volver al menú...")
            else:
                print("\nError: Opcion desconocida")
                input("Presiona ENTER para intentar de nuevo...")
        
        except ValueError:
            print("\nError: Por favor introduce solo números.")
            input("Presiona ENTER para continuar...")

if __name__ == "__main__":
    main()