# This function is used when we want 
# to response remove single dimensional entries from the shape of an array.
# Syntax: numpy.squeeze(arr,axis=None)
import numpy as np
x = np.arange(9).reshape(1,3,3)
print("Array X:",x)
y = np.squeeze(x)
print(y)
print(x.shape,y.shape)