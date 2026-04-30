import numpy as np

m, n= 3, 3
a= np.random.randint(10 , 20, (m,n))
b= np.random.randint(1, 10, (m,n))

resultado= a - b

print(f"Matriz a: \n {a}")
print(f"Matriz b: \n {b}")
print(f"a - b:\n {resultado}")