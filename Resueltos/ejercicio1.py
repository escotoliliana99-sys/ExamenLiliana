def leerDatos():
  dividendo = float(input("Escriba el dividendo: "))
  divisor = float(input("Escriba el divisor: "))
  return dividendo, divisor

def calcularResultado(dividendo, divisor):
  if divisor == 0:
    print('No se puede dividir por cero')
  else:
    if dividendo % divisor == 0.0:
      print(f'La división es exacta. Cociente: {dividendo // divisor}')
    else:
      print(f'La división no es exacta. Cociente: {dividendo // divisor} Resto: {dividendo % divisor}')

#Llamdas a las funciones
def ejercicio_1():
  dividendo, divisor = leerDatos()
  calcularResultado(dividendo, divisor)

