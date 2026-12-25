import numpy as np
a=np.array([[20,10],[10,30]])
b=np.array([50,60])
result=np.linalg.solve(a,b)
print(result)