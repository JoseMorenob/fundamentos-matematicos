import matplotlib.pyplot as plt
import os
from Poligono import *
carpeta_salida = "resultados/parte5a"



def crear_poligono_prueba():
  
    cuadrado = Poligono([(0, 0), (800, 0), (800, 800), (0, 800)])
    return cuadrado

"""
Método para calcular la envolvente convexa de un polígono 
"""
def guardar_envolvente(poligono, nombre):

    envolvente = poligono.marcha_jarvis()

    
    print(f"Envolvente Convexa de {nombre}: {envolvente.vertices}")
    print(len(envolvente.vertices))
    xs = []
    ys = []
    for p in envolvente.vertices:
        xs.append(p[0])
        ys.append(p[1])
    
    xs.append(envolvente.vertices[0][0])
    ys.append(envolvente.vertices[0][1])
    plt.figure(figsize=(12, 12))
    plt.plot(xs, ys, 'r-', linewidth=2)


    plt.axis('equal')
    plt.grid(True)

    os.makedirs(carpeta_salida, exist_ok=True)
    ruta = os.path.join(carpeta_salida, f"{nombre}.png")
    plt.savefig(ruta)
    plt.close()

if __name__ == "__main__":
    # Punto de prueba
    os.makedirs(carpeta_salida, exist_ok=True)
    i=0
    poligonos = crear_poligono()
    for poligono in poligonos:
        nombre = f"poligono_{i}"
        i+=1
        guardar_envolvente(poligono, nombre)
  
  
    
    
