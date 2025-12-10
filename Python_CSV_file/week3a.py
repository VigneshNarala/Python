# Expand the shape of an array insert a new array axis that will 
# appear at the axis position the expanded array shape
# Return a new array with the specified shape. 
# If the new array is larger than the original array, 
# then the new array is filled with repeated copies.
import numpy as np
a = np.array([[10,20],[30,40]])
print(a)
x = np.expand_dims(a,0)
print("\n",x)
r = np.expand_dims(a,1)
print("\n",r)