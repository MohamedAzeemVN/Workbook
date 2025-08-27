#cerate an array (4,5)
#a =. convert into (2,10)
import numpy as np
a=np.array([[1,1,1,1,1],[2,2,2,2,2],[3,3,3,3,3],[4,4,4,4,4]])
print(a)
print("**************************************")
b=a.reshape([2,10])
print(b)
print("**************************************")
#b. dimention--1-D
c=a.reshape([20,])
print(c)
print("**************************************")
print(c.ndim)