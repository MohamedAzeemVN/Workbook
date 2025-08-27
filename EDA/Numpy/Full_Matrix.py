import numpy as np
#2-D
a=np.full([2,4],3)
print(a)
print(a.size,a.ndim,a.shape,a.dtype)

#3-D
b=np.full([1,3,3],5)
print(b)
print(b.size,b.ndim,b.shape,b.dtype)

#1-D
c=np.full([7,],4)
print(c)
print(c.size,c.ndim,c.shape,c.dtype)