import numpy as np


X = np.array([
          [2, 1]
     ])

W1 = np.array([
     [1, -1],
     [2, 1]
])

b1 = np.array([-1, 0])

W2 = np.array([
     [1],
     [-0.5]
])

b2 = np.array([0])


Z1 = np.matmul(X, W1) + b1

A1 = np.maximum(0, Z1)

Z2 = np.matmul(A1, W2) + b2 

A2 = 1 / (1 + np.exp(-Z2)) 

y_ = A2 
y = 1

l = -(y * np.log(y_) + (1-y) * np.log(1-y_))

print(Z1)
print(A1)
print(Z2)
print(A2)
print(l)

