import numpy as np
a=np.array([5,10,22,4,5,6,9])
b=np.max(a)
print(b)
b=np.argmax(a)
print(b)
print("*********************")
a=np.array([[3,6,9,5],[17,36,14,22],[12,30,17,21]])
print(a)
print("*********************")
print(np.max(a))                # IT FINDS THE HIGHEST VALUE IN THE ARRAY METRIX
print(np.max(a,axis=0))         # IT FIND THE HIGHEST VALUE OF CORRESPONDING COLUMN
print(np.max(a,axis=1))         # IT FINDS THE HIGHEST VALUE OF CORRESPONDING ROW
print("*********************")

print(np.argmax(a))
print(np.argmax(a,axis=0))
print(np.argmax(a,axis=1))