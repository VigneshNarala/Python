# All the elements in the given data are sorted in either order or in descending order.
# Syntax: sort(object,axis,dtype,order,kind)
import numpy as np
x = np.array([[20,10],[40,30],[32,11]])
print(np.sort(x))
print(np.sort(x,0))
print(np.sort(x,1))