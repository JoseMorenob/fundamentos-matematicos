
import numpy as np
import time

"""
método apra contruir la amtriz A ocn la diagonal principal a 4, la inferio y superioir a -1 

"""
def construir_A(n):
    #construir las diagonales, la diagonal principal es 4, las diagonales adyacentes son -1
    diagonal_4=4*np.ones(n)
    diagonal_1=-1*np.ones(n-1)
    #diag te crea la diagonal a aprtir del índice que le pases,
    #el 0 es la centra entonces esa es * -4, y la superior e inferior *-1

    A=np.diag(diagonal_4)+np.diag(diagonal_1,1)+np.diag(diagonal_1,-1)
    #poner a mano los -1 en las esquinas
    A[0,n-1]=-1
    A[n-1,0]=-1
    mem_bytes = A.nbytes/1024
    print(f"Memoria utilizada por A: {mem_bytes} KB")
    return A



"""
método para recolver el sistemas ax=b con jacobi de manera ciclica
sin guarda la matriz en memoria

"""
def jacobi_ciclico(n, tol=1e-6, maxit=500):
    x = np.zeros(n)
    for k in range(maxit):
        prev = x.copy()
        for i in range(n):
            izq = prev[i-1] #calculo el anterior
            der = prev[(i+1) % n] #calculo el siguiente, con módulo para que el último se conecte con el primero
            x[i] = (1 + izq + der) / 4
        if np.linalg.norm(x - prev, np.inf) < tol: #aproximacion del error
            break
    else:
        print(f"n={n}: no convergió")
        return None
    return x
              





def jacobi(A, b, x0, tol=1.0e-6, maxit=200, verbose=True):
    if verbose:
        print("k\t\tx_k\t\t\terror")
        print(f"{0}\t\t{x0}\t\t")

    xk = x0
    for k in range(1, maxit + 1):
        xkprev = xk.copy()
        ### V1
        xk = xkprev + (b - A @ xkprev) / np.diag(A)
        ### V2
        # for i in range(A.shape[0]):
        #     suma = np.dot(A[i], xkprev)
        #     xk[i] = xkprev[i] + 1 / A[i, i] * (b[i] - suma)
        ### V3
        # for i in range(A.shape[0]):
        #     suma = 0.0
        #     for j in range(A.shape[1]):
        #         suma += A[i, j] * xkprev[j]
        #     xk[i] = xkprev[i] + 1 / A[i, i] * (b[i] - suma)
        error = np.linalg.norm(xk - xkprev, np.inf)
        if verbose:
            print(f"{k}\t\t{xk}\t\t{error:e}")
        if error < tol:
            break
    else:
        print(f"Número máximo de iteraciones {maxit} alcanzado.")
        # No sé si hay convergencia
        xk = None
    return xk


if __name__ == "__main__":
    import numpy as np
    
    valores_n = [10, 20, 100, 200, 1000, 2000, 10000, 20000]
    #resolver con jacobi midiendo tiempo
    for n in valores_n:
        A = construir_A(n)
        b = np.ones(n)
        x0 = np.zeros(n)

        t0 = time.time()
        x = jacobi(A, b, x0, 1e-6, 500, False)
        t1 = time.time()

        x_exacta = 0.5 * np.ones(n)
        error = np.linalg.norm(x - x_exacta, np.inf)
        print(f"MODELO CONSTRUCCION DE A CON JACOBIn={n}, tiempo={t1 - t0} segundos, error={error}")

    for n in valores_n:
        A = construir_A(n)
        b = np.ones(n)

        t0 = time.time()
        x = np.linalg.solve(A, b)
        t1 = time.time()

        error = np.linalg.norm(x - 0.5, np.inf)
        print(f"MODELO CONSTRUCCION DE A CON LINALG n={n} | tiempo={t1-t0}s | error={error}")

    for n in valores_n:
        mem_kb = (2 * n * 8) / 1024  # como con solo 2 vectores de tamaño n, cada uno con 8 bytes por elemento, y luego convertir a KB

        t0 = time.time()
        x = jacobi_ciclico(n, 1e-6, 500)
        t1 = time.time()

        if x is not None:
            error = np.linalg.norm(x - 0.5, np.inf)
            print(f"JACOBI CICLICO n={n:} | tiempo={t1-t0}s | error={error} | memoria={mem_kb} KB")
