import numpy as np

m, n= 3, 2
p, q= 2, 4

A= np.random.randint(1, 5, (m, n))
B= np.random.randint(1, 5, (p, q))

resultado= A @ B

print("Matriz A: \n",A)
print("Matriz B: \n",B)
print("Resultado del producto: \n",resultado)
