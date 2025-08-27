import numpy as np
#1-D
a=np.array([1,2,3,4,5])
print(np.sum(a))

#2-D
b=np.array([[3,2,1],[7,5,3],[1,5,9],[4,5,6]])
print(np.sum(b))

c=np.array(np.sum(b,axis=0))
d=np.array(np.sum(b,axis=1))
print(c,d)




