def leerDatos():
  discm=(float(input("Ingrese una distancia en cm: ")))
  return discm

def calcularResultado(discm):
  if discm<=0:
    print("escriba una distancia mayor que cero")
  else:
    km=int(discm/100000)
    mt=int((discm%100000)/100)
    cm=int((discm%100))
  return km,mt,cm, discm

def mostrarResultado(km,mt,cm, discm):
  print(f" {discm} centímetros son {km} km {mt} m {cm} cm")
  return

#Llamadas a las funciones
def ejercicio_3():
    discm=leerDatos()
    km,mt,cm, discm=calcularResultado(discm)
    mostrarResultado(km,mt,cm, discm)