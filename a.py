import numpy as np 

x = np.array([1.5, 0])

w = np.array([
     [1],
     [-1]
])

b = np.array([0.5])

y = x @ w + b

print(y)

y_ = 1 / (1 + np.exp(-2))

print(y_)

l = -(np.log(y_))

print(l)