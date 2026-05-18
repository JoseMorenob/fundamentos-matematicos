import matplotlib.pyplot as plt
import os
from Poligono import *
carpeta_salida = "resultados/parte3"



def crear_poligono_prueba():
  
    cuadrado = Poligono([(0, 0), (800, 0), (800, 800), (0, 800)])
    return cuadrado

def guardar_triangulacion_completa(poligono, nombre_poligono, carpeta_salida):
  
    triangulos = poligono.Ear_Clipping()
    
    plt.figure(figsize=(8, 8))
    plt.title(f'Triangulación: {nombre_poligono}')
    
    for u, v, w in triangulos:
        xs = [u[0], v[0], w[0], u[0]] #hay que poner u de nuevo para que sea cerrado 
        xy = [u[1], v[1], w[1], u[1]]
      
        plt.plot(xs, xy, 'b-', linewidth=1.5) 

    plt.axis('equal')
    plt.grid(True)
    
    os.makedirs(carpeta_salida, exist_ok=True)
    ruta = os.path.join(carpeta_salida, f"{nombre_poligono}.png")
    
    plt.savefig(ruta)
    plt.close()

if __name__ == "__main__":
    # Punto de prueba
    i=0
    poligonos = crear_poligono()
    for poligono in poligonos:
        nombre = f"poligono_{i}"
        i+=1
      
        guardar_triangulacion_completa(poligono, nombre, carpeta_salida)
  
  
    
    
