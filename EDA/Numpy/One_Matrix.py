#2-D
import numpy as np
a=np.ones([3,2],dtype=int)
print(a)
print(a.size,a.dtype,a.ndim,a.shape)

#1-D
b=np.ones([7,],dtype=int)
print(b)
print(b.ndim,b.shape,b.dtype,b.size)

#3-D
c=np.ones([1,4,4],dtype=int)
print(c)
print(c.ndim,c.shape,c.dtype,c.size)