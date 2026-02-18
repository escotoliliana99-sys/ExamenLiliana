from Ejercicios.ejercicio3 import ejercicio_3
from Resueltos.ejercicio1 import ejercicio_1
from Resueltos.ejercicio2 import ejercicio_2

def menuPrincipal():
    while True:
        print("\n ::Menú:: ")
        print("1. Ejercicio 1")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("4. Salir")
        
        op=int(input("Ingrese la opción deseada: "))
        match(op):
            case 1:
                ejercicio_1()
            case 2:
                ejercicio_2()
            case 3:
                ejercicio_3()
            case 4:
                print("Hasta pronto")
                break
            case _:
                print("Ingrese un dato válido")
