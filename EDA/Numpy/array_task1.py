#create an array of (4,4)
#1.convert into (2,8)

import numpy as np
arr=np.array([[1,1,1,1],[2,2,2,2],[3,3,3,3],[4,4,4,4]])
print(arr)
print('*'*100)
arr1=arr.reshape([2,8])
print(arr1)

#2. convert into 3-D
arr2=arr.reshape([1,4,4])
print(arr2)
print(arr2.ndim)