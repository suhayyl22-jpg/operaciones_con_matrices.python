import numpy as np

print("====================================")
print(" T1: OPERACIONES CON MATRICES 3x3 ")
print("====================================\n")

# =========================================
# 🔹 MATRICES BASE PARA LOS EJERCICIOS
# =========================================
A = np.array([[2, 1, 3],
              [0, 4, 5],
              [1, 2, 1]])

B = np.array([[1, 0, 2],
              [3, 1, 0],
              [4, 2, 1]])

C = np.array([[5, 2, 1],
              [1, 3, 2],
              [0, 1, 4]])

# =========================================
# 🔹 1. SUMA DE MATRICES (3 EJERCICIOS)
# =========================================
print("=== SUMA DE MATRICES ===\n")

# Ejercicio 1
print("Ejercicio 1: A + B")
print("Procedimiento: sumar elemento a elemento")
print(A, "\n+\n", B)
print("Resultado:\n", A + B, "\n")

# Ejercicio 2
print("Ejercicio 2: B + C")
print(B, "\n+\n", C)
print("Resultado:\n", B + C, "\n")

# Ejercicio 3
print("Ejercicio 3: A + C")
print(A, "\n+\n", C)
print("Resultado:\n", A + C, "\n")

# =========================================
# 🔹 2. RESTA DE MATRICES (3 EJERCICIOS)
# =========================================
print("=== RESTA DE MATRICES ===\n")

# Ejercicio 1
print("Ejercicio 1: A - B")
print("Procedimiento: restar elemento a elemento")
print("Resultado:\n", A - B, "\n")

# Ejercicio 2
print("Ejercicio 2: B - C")
print("Resultado:\n", B - C, "\n")

# Ejercicio 3
print("Ejercicio 3: A - C")
print("Resultado:\n", A - C, "\n")

# =========================================
# 🔹 3. PRODUCTO POR ESCALAR (3 EJERCICIOS)
# =========================================
print("=== PRODUCTO POR ESCALAR ===\n")

# Ejercicio 1
k1 = 2
print(f"Ejercicio 1: {k1} * A")
print("Procedimiento: multiplicar cada elemento por el escalar")
print("Resultado:\n", k1 * A, "\n")

# Ejercicio 2
k2 = -3
print(f"Ejercicio 2: {k2} * B")
print("Resultado:\n", k2 * B, "\n")

# Ejercicio 3
k3 = 4
print(f"Ejercicio 3: {k3} * C")
print("Resultado:\n", k3 * C, "\n")

# =========================================
# 🔹 4. MULTIPLICACIÓN DE MATRICES (3 MÉTODOS)
# =========================================

print("====================================")
print(" MULTIPLICACIÓN DE MATRICES ")
print("====================================\n")

# MATRICES PARA MULTIPLICAR
M1 = np.array([[1, 2, 1],
               [0, 1, 0],
               [2, 3, 4]])

M2 = np.array([[2, 1, 0],
               [1, 0, 2],
               [3, 1, 1]])

print("Matriz M1:\n", M1)
print("Matriz M2:\n", M2, "\n")

# -----------------------------------------
# 🔹 MÉTODO 1: MULTIPLICACIÓN DIRECTA
# -----------------------------------------
print("=== MÉTODO 1: Multiplicación directa ===")
resultado_directo = np.dot(M1, M2)
print("Resultado M1 * M2:\n", resultado_directo, "\n")

# -----------------------------------------
# 🔹 MÉTODO 2: SISTEMA DE ECUACIONES (A·X = B)
# -----------------------------------------
print("=== MÉTODO 2: Sistema de ecuaciones ===")
print("Se plantea M1 * X = resultado_directo")

# Resolver sistema para verificar
if np.linalg.det(M1) != 0:
    X = np.linalg.solve(M1, resultado_directo)
    print("Solución X:\n", X)
    
    print("\nVerificación: M1 * X")
    print(np.dot(M1, X))
else:
    print("No se puede usar este método porque det(M1)=0")
print()

# -----------------------------------------
# 🔹 MÉTODO 3: MÉTODO DE GAUSS (PASO A PASO)
# -----------------------------------------
print("=== MÉTODO 3: Eliminación de Gauss ===")

def gauss_multiplicacion(A, B):
    print("\nProcedimiento Gauss aplicado por columnas:")
    resultado = np.zeros((A.shape[0], B.shape[1]))
    
    for i in range(A.shape[0]):
        for j in range(B.shape[1]):
            suma = 0
            print(f"\nElemento ({i},{j}):")
            for k in range(A.shape[1]):
                print(f"{A[i][k]} * {B[k][j]}")
                suma += A[i][k] * B[k][j]
            resultado[i][j] = suma
            print("Resultado parcial:", suma)
    
    return resultado

resultado_gauss = gauss_multiplicacion(M1, M2)

print("\nResultado por Gauss:\n", resultado_gauss)

# -----------------------------------------
# 🔹 MÉTODO 4: COFACTORES (USANDO DETERMINANTES)
# -----------------------------------------
print("\n=== MÉTODO 4: Cofactores (verificación indirecta) ===")

det_M1 = np.linalg.det(M1)
det_M2 = np.linalg.det(M2)
det_producto = np.linalg.det(resultado_directo)

print("det(M1) =", det_M1)
print("det(M2) =", det_M2)
print("det(M1*M2) =", det_producto)

print("\nVerificación: det(M1*M2) = det(M1) * det(M2)")
print(det_M1 * det_M2)
