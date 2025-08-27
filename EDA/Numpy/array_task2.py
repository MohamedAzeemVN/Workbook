#create an array (2,3)
#1. convert into any other order

import numpy as np
a=np.array([[4,5,6],[9,2,3]])
print(a)
print("**********************************")
b=a.reshape(3,2)
print(b)

#2. 3-D
print("**************************************")
c=a.reshape([1,3,2])
print(c)
print("**************************************")
print(c.ndim)
