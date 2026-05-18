import matplotlib.pyplot as plt
import os
from Poligono import *
carpeta_salida = "resultados/parte4"



def crear_poligono_prueba():
  
    cuadrado = Poligono([(0, 0), (800, 0), (800, 800), (0, 800)])
    return cuadrado

def guardar_area(poligono):
  
    area = poligono.calcular_area()
    #poligono.mostrar()  
    print(f"Área del polígono: {area}")

if __name__ == "__main__":
    # Punto de prueba
    os.makedirs(carpeta_salida, exist_ok=True)
    poligonos = crear_poligono()
    for poligono in poligonos:

        #nombre = f"poligono_{poligonos.index(poligono)}"
        guardar_area(poligono)
  
  
    
    
