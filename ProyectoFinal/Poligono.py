import matplotlib.pyplot as plt
import json
import os
import numpy as np
#clase poligono
#represetnada por una lista de vertices
#cada vertice es una tupla (x, y)
#como es un poligono simple (cerrado y sin interssecinoes)
# a partir de del convección de introducirlos de maenra horaria o antihoraria,
#se pueden representar graficamente

class Poligono:
    def __init__(self, vertices):
        self.vertices = vertices
    
    def __iter__(self):
        return iter(self.vertices)
    
    """"
    Método para mostrar el poligono utilizando matplotlib 
    """
    def mostrar(self):
        xs = []
        ys = []
        for punto in self.vertices:
            xs.append(punto[0])
            ys.append(punto[1])
        xs.append(xs[0])
        ys.append(ys[0])
        plt.plot(xs, ys, 'b-')
        plt.fill(xs, ys, alpha=0.3)
        plt.axis('equal')
        plt.grid(True)
        plt.show()
    """
    Método para guardar el poligono utilizando matplotlib"""
    def guardar(self, ruta):
        xs = []
        ys = []
        #obtener las x y las y de los vertices
        for punto in self.vertices:
            xs.append(punto[0])
            ys.append(punto[1])
        xs.append(xs[0])
        ys.append(ys[0])
        plt.figure(figsize=(8, 8))
        plt.plot(xs, ys, 'b-')
        plt.fill(xs, ys, alpha=0.3)
        plt.axis('equal')
        plt.grid(True)
        plt.savefig(ruta)
        plt.close()
    """
    Método que calcula si un punto está dentro del polígono
    Asume que el polígono es un polígono simple
    Para saber si está dentro se utiliza el algoritmo de raycasting consiste en:
    - Se traza una linea orizontal para saber cuantas veces socha esta linea con las aristas del polígono
        Si es un número par está fuera
        Si es un número impar está dentro
    da igual horario o antihorario

    """
    def punto_dentro(self, punto):
        x, y = punto

        intersecciones = 0
        n = len(self.vertices)

        for i in range(n):
            x1, y1 = self.vertices[i-1]
            x2, y2 = self.vertices[i]
            if(x1<x and x2<x): #si ambos vertices estan a la izquierda del punto, no puede haber interseccion
                continue
         
            if (y > y1) != (y > y2): 
                
               
                x_inter = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                
               
                if x_inter >= x:
                    intersecciones += 1

        return intersecciones % 2 == 1
    """
   Método auxiliar para el algoritmo de triangulacion ear clipping
   este metodo a aprtir de tres puntos devuelve true o false dependiendo de si es oreja o no el triangulo formado
    TIENE QUE SER PARA POLIGONO ANTIHORARIO
    si esta en horario se queda en bucle infinito
    es_oreja siemore devuelve false y entonces el emtodo ear_clipping no sale del bucle 
      para que funcione en horario
      de esto   
        if self.orientacion(u, v, w) <= 0:
            return False
        a esto
           if self.orientacion(u, v, w) >= 0:
            return False

    """
    def es_oreja(self, u, v, w, vertices_copiados):
        #si es negativo o cero no va 
        #si es positivo,  es convexo
        #si es negativo, es concavo 
        #para antihorario 
        if self.orientacion(u, v, w) <= 0:
            return False

        triangulo_uvw = Poligono([u, v, w])
        for vert in vertices_copiados:
            if vert!=u and vert!=v and vert!=w:
                # Ignoramos los propios vértices que forman el triángulo
                if triangulo_uvw.punto_dentro(vert):# Si cualquier otro vértice del polígono está dentro del triángulo, no es oreja
                    return False
            

        return True 
    """
    El algoritmo de Ear Clipping se basa en la identificación y eliminación iterativa de "orejas".
    
    Se recorren los vértices consecutivos u, v, w, forman una oreja si:
       - El vértice central 'v' es convexo. np cross negativo. por lo que trabajo con poligonos antihorarios
       - El segmento 'uw' es una diagonal.
       - No existe ningún otro vértice del polígono dentro del triángulo uvw.

    Si se detecta una oreja se elimina el vertice v y se guarda el triángulo uvw como parte de la triangulación.

     Se repite el proceso hasta que solo quedan 3 vértices, devolviendo la lista completa de los (n-2) triángulos obtenidos.
     TIENE QUE SER PARA POLIGONO ANTIHORARIO
   
     lo que se define como pico en antihorario con orientacion positiva, en horario seria con orientacion negativa

    """
    def Ear_Clipping(self):
        #implementación el algoritmo de ear clipping para triangulizar el poligono
        #todo polígono simple con vértices tiene al menos dos "orejas" que no se solapan
        
        if(len(self.vertices) < 3):
            return []   

        triangulos = []
        vertices=self.vertices.copy()
        i=0
        while len(vertices) > 3:   
            for i in range(len(vertices)):
                u = vertices[(i-1)%len(vertices)]
                v = vertices[i]
                w = vertices[(i+1)%len(vertices)]
                if self.es_oreja(u, v, w, vertices):
                    triangulos.append((u, v, w))
                    vertices.pop(i)
                    break
        if len(vertices) == 3:
            triangulos.append(tuple(vertices))

        print(" N-2==NUMERO TRIANGULOS?", len(triangulos) == len(self.vertices)-2)
        return triangulos

    """
    Para calcular el area de un poligono
    - se triangula el poligono con el algoritmo de ear clipping y se suman las areas de los triangulos obtenidos
     -el area de cada triangulo se calcula con el producto cruzado de dos de sus lados dividido entre 2 (elegante)
    tambien tiene que ser antihorario por usar ear clipping que necesita que sea antihorairo 
    """
    def calcular_area(self):
        area=0
        triangulos=self.Ear_Clipping()
        for u, v, w in triangulos:
            # El producto cruzado dividido entre 2 es el área del triángulo
            area_triangulo = abs(self.orientacion(u, v, w)) / 2.0
            area += area_triangulo
        return area
    """
    Para la envolvente convexa, de un poligono simple en orden antihhorario
    - Se busca el punto inical mas a la abajo zquierda
    - Se recorre poligono a poligono buscando el que forme una orientacion menor a mi punto actual,
    - Una vez encontrado se añade a la envolvente y se repite el proceso hasta volver al punto inicial
    - El resultado es la lista de vertices de la envolvente convexa en orden antihorario
     Todo poligono simple tiene una envolvente convexa que es un subconjunto de sus vertices, por lo que el resultado siempre sera correcto
    puede ser horario u antihorario 
    para que funcione en horario 
      if orientacion < 0:  # verts está a la derecha de candidato
                    candidato = verts
    pasaria a 
  if orientacion > 0:  # verts está a la derecha de candidato
                    candidato = verts

    """
    def marcha_jarvis(self):
        # Implementación del algoritmo de Marcha de Jarvis para encontrar la envolvente convexa
        if len(self.vertices) < 3:
            return self.vertices
        punto_inicial = self.vertices[0]
        jarvis = []
       
        for i in self.vertices:
            if (i[1] < punto_inicial[1]) or (i[1] == punto_inicial[1] and i[0] < punto_inicial[0]):
                punto_inicial = i
        punto_actual = punto_inicial
        while True:
            jarvis.append(punto_actual)
            candidato = self.vertices[0]
            if candidato == punto_actual:
                candidato = self.vertices[1]
            for verts in self.vertices:
                if verts == punto_actual or verts == candidato:
                    continue
                orientacion = self.orientacion(punto_actual, candidato, verts)
                if orientacion < 0:  # verts está a la derecha de candidato
                    candidato = verts

            punto_actual = candidato
            if punto_actual == punto_inicial:
                break   

        return Poligono(jarvis) 

    def invertir_vertices(self):
        self.vertices.reverse()

    

         

       
    """
    Método auxiliar para calcular la orientación de tres puntos
    Devuelve un valor positivo si p1, p2, p3 están en sentido antihorario VAN IZQUIERDA
    horario, negativo si están en sentido horario  VAN DERECHA
    cero si son colineales.
   
    """
    @staticmethod
    def orientacion(p1, p2, p3):
        a = np.array(p1)
        b = np.array(p2)
        c = np.array(p3)

        v = c - a
        u = b - a

        cross = np.cross(u, v)#numpy cross no es conmutativo el roden importa
        return cross

def crear_poligono():
    poligonos = []
    carpeta = "interesting-polygon-archive-master/json"
    
    for archivo in sorted(os.listdir(carpeta)):
        if archivo.endswith('.json'):
            ruta = os.path.join(carpeta, archivo)
            with open(ruta, 'r') as f:
                datos = json.load(f)    
                if len(datos) == 1:
                    vertices = datos[0]
                    poligonos.append(Poligono(vertices))
    
    return poligonos


if __name__ == "__main__":
    carpeta_salida = "resultados/parte1"
    poligonos = crear_poligono()
    i=0
    for poligono in poligonos:
        ruta_archivo = os.path.join(carpeta_salida, f"{i}.png")
        i+=1
        os.makedirs(carpeta_salida, exist_ok=True)
        poligono.guardar(ruta_archivo)
       