import numpy as np

# Seed
np.random.seed(42)

# 1. Matricele
A = np.random.randint(1, 11, (4, 3))
B = np.random.randint(1, 11, (3, 5))

print("Matricea A:")
print(A)

print("\nMatricea B:")
print(B)

# 2. Produsul matriceal
C = A @ B

print("\nProdusul C = A @ B:")
print(C)

# 3. Statistici
print("\nSuma tuturor elementelor din C:", np.sum(C))
print("Media pe fiecare coloana:", np.mean(C, axis=0))
print("Valoarea maxima:", np.max(C))

# 4. BONUSpython opera
M = np.random.randint(1, 10, (3, 3))

print("\nMatricea M:")
print(M)

inv_M = np.linalg.inv(M)
det_M = np.linalg.det(M)

print("\nInversa lui M:")
print(inv_M)

print("\nDeterminantul lui M:", det_M)

print("\nVerificare M * inv(M) ≈ I:")
print(np.allclose(M @ inv_M, np.eye(3)))