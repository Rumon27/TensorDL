import numpy as np 

X = np.array([
     [0,0],
     [0,1],
     [1,0],
     [1,1]
], dtype= float)

y = np.array([
     [0],
     [1],
     [1],
     [0]    
], dtype=float)

np.random.seed(42)

W1 = np.random.randn(2,4)
b1 = np.zeros((1, 4))

W2 = np.random.randn(4, 1)
b2 = np.zeros((1, 1))

Z1 = X @ W1 + b1 
A1 = np.tanh(Z1)

Z2 = A1 @ W2 + b2
A2 = 1 / (1 + np.exp(-Z2))

y_ = A2

print(y_)


