#i-D
import numpy as np
a=np.array([5,33,4,2,1,8,9])
b=np.sort(a)                #IT SORT IN ASCENDING ORDER
print(a)
print(b)
print("*****************************")
b=np.sort(a)[::-1]          #IT sort in descending order
print(b)
print("*****************************")

#2-D
a=np.array([[2,4,1,6],[3,2,4,5],[1,3,5,2]])
print(a)
print("*****************************")
b=np.sort(a)                #it sort in row wise
print(b)
print("*****************************")
b=np.sort(a,axis=0)         #it sort in coloumn wise
print(b)


