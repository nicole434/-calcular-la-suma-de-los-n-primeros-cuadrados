import time

# Algoritmo de fuerza bruta (iterativo)
def suma_cuadrados_bruta(n):
    suma = 0
    for i in range(1, n+1):
        suma += i**2
    return suma

# Algoritmo optimo (formula matematica)
def suma_cuadrados_optima(n):
    return n * (n + 1) * (2 * n + 1) // 6

# Numero de elementos
n = 10_000_000

# Medicion de tiempo algoritmo de fuerza bruta
inicio_bruta = time.time()
resultado_bruta = suma_cuadrados_bruta(n)
fin_bruta = time.time()
tiempo_bruta = fin_bruta - inicio_bruta

print(f"Suma de cuadrados (fuerza bruta): {resultado_bruta}")
print(f"Tiempo de ejecucion (fuerza bruta): {tiempo_bruta:.6f} segundos\n")

# Medicion de tiempo algoritmo óptimo
inicio_optima = time.time()
resultado_optima = suma_cuadrados_optima(n)
fin_optima = time.time()
tiempo_optima = fin_optima - inicio_optima

print(f"Suma de cuadrados (optima): {resultado_optima}")
print(f"Tiempo de ejecución (optima): {tiempo_optima:.6f} segundos")

