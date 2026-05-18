import matplotlib.pyplot as plt
import os
from Poligono import *
carpeta_salida = "resultados/parte2"
#recibe un VECTOR DE POLIGONOS 
def comprobar_punto_en_poligonos(poligonos, punto):
    indice=0
    resultados = []
    for i in poligonos:
        dentro = i.punto_dentro(punto)
        xs = []
        ys = []
        for vert in i:
            xs.append(vert[0])
            ys.append(vert[1])

    
        xs.append(xs[0])
        ys.append(ys[0])

        plt.figure(figsize=(6, 6))
        plt.plot(xs, ys, 'b-')
        plt.fill(xs, ys, alpha=0.3)
        if dentro:
           color = 'green'   
        else:
           color =  'red'
        plt.scatter([punto[0]], [punto[1]], color=color, zorder=5)
        plt.title('Dentro o Fuera')
        plt.axis('equal')
        plt.grid(True)
        ruta = os.path.join(carpeta_salida, f"poligono_{indice}.png")
        indice=indice+1
        plt.savefig(ruta)
        plt.close()
       # plt.show()

        resultados.append(dentro)

    return resultados


def crear_poligono_prueba():
  
    cuadrado = Poligono([(0, 0), (800, 0), (800, 800), (0, 800)])
    return cuadrado

if __name__ == "__main__":
    # Punto de prueba
    punto = (500, 500)
    poligonos = crear_poligono()
    os.makedirs(carpeta_salida, exist_ok=True)
    resultados = comprobar_punto_en_poligonos(poligonos, punto)
    for dentro in resultados:
        if dentro:
            print(f"El punto {punto} está dentro del polígono.")
        else:
            print(f"El punto {punto} NO está dentro del polígono.")
  
    
    
