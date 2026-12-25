import numpy as np 
a=np.array([[2,2],[9,5]])
b = np.array([[2, 2],
              [1, 4]])
c=a+b

print(c)
#print(a)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.ndim)
#print(np.dot(a,b))
print(a@b)
