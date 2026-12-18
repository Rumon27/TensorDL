import numpy as np 

x = np.array([2.0])
y = np.array([1.0])

w = np.array([0.2])
b = 0.1

learning_rate = 0.1

for epoch in range(1, 6):
     y_pred = x * w + b 
     
     loss = 0.5 * np.mean((y_pred - y) ** 2)
     
     error = y_pred - y 
     
     dw = np.mean(error * x)
     db = np.mean(error)
     
     w -= learning_rate * dw 
     b -= learning_rate * db 
     
     print(f"Epoch {epoch}: Loss = {loss:.5f}")

print("Final Weight: ", w)
print("Final Bias: ", b)