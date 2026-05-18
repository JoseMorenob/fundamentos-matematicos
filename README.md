# 📐 Fundamentos Matemáticos — Proyecto Final

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-013243?logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-orange)
![Algoritmos Geométricos](https://img.shields.io/badge/Geometría%20Computacional-Polígonos-green)
![Métodos Numéricos](https://img.shields.io/badge/Métodos%20Numéricos-Jacobi-purple)
![UTAD](https://img.shields.io/badge/UTAD-Computación%20Gráfica%2C%20Simulación%20y%20RV-red)

Repositorio para el proyecto final de **Fundamentos Matemáticos** del **Máster en Computación Gráfica, Simulación y Realidad Virtual** de la [U-tad](https://u-tad.com). Contiene implementaciones de algoritmos geométricos clásicos (triangulación, envolvente convexa, test de inclusión de puntos) y métodos numéricos iterativos (Jacobi), aplicados sobre una colección de polígonos reales.

> 🎓 **U-tad — Centro Universitario de Tecnología y Arte Digital**
> Máster en Computación Gráfica, Simulación y Realidad Virtual

---

## 📁 Estructura del Repositorio

```
fundamentos-matematicos/
│
├── matematicas/ProyectoFinal/          # Proyecto de Geometría Computacional
│   ├── Poligono.py                     # Clase base + todos los algoritmos geométricos
│   ├── Ej2.py                          # Ejercicio 2: Punto dentro del polígono
│   ├── Ej3.py                          # Ejercicio 3: Triangulación Ear Clipping
│   ├── Ej4.py                          # Ejercicio 4: Cálculo de área
│   ├── Ej5a.py                         # Ejercicio 5a: Envolvente convexa (Jarvis March)
│   └── interesting-polygon-archive-master/
│       └── json/                       # Colección de polígonos reales en formato JSON
│
├── FUMA/LAB/                           # Laboratorio de Métodos Numéricos
│   └── jacobi.py                       # Método de Jacobi + benchmarks
│
└── README.md
```

---

## 🔬 Módulo de Geometría Computacional

### `Poligono.py` — Clase base y algoritmos

La clase `Poligono` encapsula un polígono simple como lista de vértices `(x, y)` y provee los algoritmos geométricos implementados desde cero.

> ⚠️ **Convención importante:** Los algoritmos de triangulación y envolvente convexa asumen vértices en **sentido antihorario**. Si el polígono está en sentido horario, el método `invertir_vertices()` invierte el orden.

#### Método auxiliar: Orientación de tres puntos

```
p2
 \
  \  ← signo del producto cruzado
   \
p1 ——→ p3
```

```python
@staticmethod
def orientacion(p1, p2, p3) -> float
```

Calcula el **producto vectorial** `(p2 - p1) × (p3 - p1)`:
- **> 0** → giro antihorario (izquierda)
- **< 0** → giro horario (derecha)
- **= 0** → puntos colineales

Este método es la piedra angular de todos los demás algoritmos.

---

### `Ej2.py` — Test de inclusión: Ray Casting

**Algoritmo:** *Ray Casting* (lanzamiento de rayos)

**Idea:** Trazar un rayo horizontal desde el punto de consulta hacia la derecha e contar cuántas aristas del polígono lo cruzan.

```
          |   polígono
          |  /\
   punto──┼─/──\──→ rayo
          |/    \
          |      \___
          |
   cruces = 2 → FUERA (par)
   cruces = 1 → DENTRO (impar)
```

**Complejidad:** O(n) por punto, donde n es el número de vértices.

**Visualización:** Genera imágenes en `resultados/parte2/` donde el punto aparece en verde (dentro) o rojo (fuera) sobre el polígono.

```bash
python Ej2.py
```

Salida esperada:
```
El punto (500, 500) está dentro del polígono.
El punto (500, 500) NO está dentro del polígono.
...
```

---

### `Ej3.py` — Triangulación: Ear Clipping

**Algoritmo:** *Ear Clipping* (recorte de orejas)

**Fundamento matemático:** Todo polígono simple con n ≥ 3 vértices tiene **al menos 2 orejas** (Two Ears Theorem, Meisters 1975). Una *oreja* es un triángulo formado por tres vértices consecutivos u–v–w tal que:
1. El vértice central `v` es **convexo** (orientación positiva en sentido antihorario)
2. El triángulo uvw **no contiene** ningún otro vértice del polígono

```
         u ————— w       ← diagonal válida (cuerda interior)
          \     /
           \   /
            \ /
             v            ← oreja: vértice a recortar
```

**Proceso iterativo:**
```
Polígono(n) → eliminar oreja v → Polígono(n-1) → ... → Triángulo
```

Resultado: exactamente **n – 2** triángulos para un polígono de n vértices.

**Complejidad:** O(n²) en el caso general.

```bash
python Ej3.py
```

Las triangulaciones se guardan en `resultados/parte3/`.

---

### `Ej4.py` — Cálculo de Área

**Técnica:** Triangulación + producto vectorial

El área de un triángulo con vértices u, v, w se obtiene como:

```
         |u × v + v × w + w × u|
Área =  ─────────────────────────
                    2
```

equivalente a la mitad del módulo del producto cruzado de dos de sus lados:

```
Área(u,v,w) = |orientacion(u, v, w)| / 2
```

El área total del polígono es la suma de las áreas de los n–2 triángulos de la triangulación Ear Clipping.

```bash
python Ej4.py
```

Salida esperada:
```
Área del polígono: 245312.5
Área del polígono: 89045.0
...
```

---

### `Ej5a.py` — Envolvente Convexa: Marcha de Jarvis

**Algoritmo:** *Jarvis March* (también llamado *Gift Wrapping*, o envoltura de regalo)

**Idea:** A partir del punto más bajo-izquierdo, en cada paso se selecciona el vértice que forma el giro más "a la derecha" respecto al candidato actual, hasta volver al punto inicial.

```
            ·
           /|\
          / | \
  inicio ·  |  · ← siguiente más a la derecha
          \ | /
           \|/
            ·
```

**Proceso:**
```
1. Punto inicial: mínimo (y, x)
2. Para cada paso: buscar verts tal que orientacion(actual, candidato, verts) < 0
3. Avanzar hasta cerrar el ciclo
```

**Complejidad:** O(n·h), donde h es el número de vértices de la envolvente (óptimo cuando h << n).

```bash
python Ej5a.py
```

Las envolventes se guardan en `resultados/parte5a/`.

---

## 🔢 Módulo de Métodos Numéricos

### `FUMA/LAB/jacobi.py` — Método de Jacobi

Laboratorio de métodos numéricos iterativos aplicado a un sistema tridiagonal circulante.

#### El sistema a resolver

Se construye la matriz **A** de tamaño n×n con estructura circulante:

```
A = | 4  -1   0   0  -1 |
    |-1   4  -1   0   0 |
    | 0  -1   4  -1   0 |
    | 0   0  -1   4  -1 |
    |-1   0   0  -1   4 |
```

con vector independiente `b = [1, 1, ..., 1]`. La solución exacta es `x* = [0.5, 0.5, ..., 0.5]`.

Este sistema proviene de la discretización del **problema de Poisson circular en 1D**.

#### Tres implementaciones comparadas

**1. Jacobi clásico (con matriz A explícita)**

```python
def jacobi(A, b, x0, tol=1e-6, maxit=200)
```

Iteración: `x^(k+1) = x^(k) + D⁻¹·(b - A·x^(k))`

donde D = diag(A). Converge si la matriz es **estrictamente diagonal dominante**.

**2. Resolución directa con `np.linalg.solve`**

Baseline de comparación (factorización LU interna de NumPy).

**3. Jacobi cíclico (sin construir A — ahorro de memoria)**

```python
def jacobi_ciclico(n, tol=1e-6, maxit=500)
```

Explota la estructura circulante de A: en cada iteración, para el índice `i` solo necesita los vecinos `i-1` e `i+1` (con aritmética modular para el caso circular). **No almacena la matriz**, usando solo O(n) de memoria frente a O(n²).

```
Memoria jacobi_ciclico(n): 2 × n × 8 bytes   (solo dos vectores)
Memoria jacobi(A, n×n):    n² × 8 bytes       (la matriz completa)
```

#### Benchmarks incluidos

```bash
cd FUMA/LAB
python jacobi.py
```

Salida esperada (extracto):
```
Memoria utilizada por A: 800.0 KB
MODELO CONSTRUCCION DE A CON JACOBI n=10, tiempo=0.0012s, error=3.33e-07
...
JACOBI CICLICO n=10000 | tiempo=2.34s | error=4.21e-07 | memoria=156.25 KB
```

Los valores de `n` evaluados son: `[10, 20, 100, 200, 1000, 2000, 10000, 20000]`.

---

## ⚙️ Dependencias e Instalación

```bash
pip install numpy matplotlib
```

| Librería    | Uso                              |
|-------------|----------------------------------|
| `numpy`     | Álgebra lineal, producto cruzado |
| `matplotlib`| Visualización de polígonos       |
| `json`, `os`| Carga de datos (stdlib)         |

---

## 🚀 Cómo ejecutar

Todos los scripts del Proyecto Final deben ejecutarse **desde el directorio `matematicas/ProyectoFinal/`** para que las rutas relativas a `interesting-polygon-archive-master/json/` funcionen correctamente.

```bash
cd matematicas/ProyectoFinal

# Ejercicio 1 — Visualizar polígonos
python Poligono.py

# Ejercicio 2 — Test punto dentro/fuera
python Ej2.py

# Ejercicio 3 — Triangulación Ear Clipping
python Ej3.py

# Ejercicio 4 — Cálculo de áreas
python Ej4.py

# Ejercicio 5a — Envolvente convexa Jarvis March
python Ej5a.py
```

```bash
cd FUMA/LAB

# Laboratorio Jacobi (benchmarks)
python jacobi.py
```

Los resultados de imagen se guardan automáticamente en subcarpetas `resultados/parteX/`.

---

## 📊 Polígonos de prueba

La carpeta `interesting-polygon-archive-master/` contiene una colección de **polígonos reales y de referencia** utilizados habitualmente en benchmarks de geometría computacional:

| Nombre            | Descripción                          |
|-------------------|--------------------------------------|
| `eberly-*`        | Polígonos de prueba de David Eberly  |
| `held-*`          | Test suite de Held (triangulación)   |
| `matisse-*`       | Siluetas de obras de Matisse         |
| `mapbox-building` | Contorno de edificio real            |
| `skimage-horse`   | Silueta de caballo (scikit-image)    |
| `mei-*`           | Polígonos de Mei et al.              |

---

## 📝 Notas de implementación

- **Sentido antihorario obligatorio:** El Ear Clipping y la orientación positiva asumen vértices en sentido antihorario. Si el polígono está en sentido horario, se puede usar `poligono.invertir_vertices()` antes de l