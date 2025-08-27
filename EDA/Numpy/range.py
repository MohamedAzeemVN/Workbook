# #in arrays we use arange function:
#
# import numpy as np
# a=np.arange(1,26)
# print(a)
# b=a.reshape(5,5)
# print(b)
# print("*****************************")
#
#
# #create 1-30 in 1 dimention and covert it into 2D
# a=np.arange(1,31)
# print(a)
# print("*****************************")
# b=a.reshape(5,6)
# print(b)



import numpy as np
input_line = input().split()
shape1 = []
for s in input_line:
    shape1.append(int(s))
if shape1[0]==1:
    input_line1 = input().split()
    shape2 = []
    input_line2 = input().split()
    shape3 = []
    for s in input_line1:
        shape2.append(int(s))
    for s in input_line2:
        shape3.append(int(s))
    x = np.array(shape2)
    a = x.reshape(shape1)

    y = np.array(shape3)
    b = y.reshape(shape1)

    c = np.add(a, b)
    print(c)
    d = np.subtract(a, b)
    print(d)
    e = np.multiply(a, b)
    print(e)
    g = np.floor_divide(a, b)
    print(g)
    h = np.mod(a, b)
    print(h)
    j = np.power(a, b)
    print(j)

elif shape1[0]>1:
    input_line1 = input().split()
    shape2 = []
    input_line2 = input().split()
    shape3 = []
    for s in input_line1+input_line2:
        shape2.append(int(s))
    input_line4 = input().split()
    shape4 = []
    input_line5 = input().split()
    shape5 = []
    for s in input_line4+input_line5:
        shape3.append(int(s))
    x = np.array(shape2)
    a = x.reshape(shape1)

    y = np.array(shape3)
    b = y.reshape(shape1)

    c = np.add(a, b)
    print(c)
    d = np.subtract(a, b)
    print(d)
    e = np.multiply(a, b)
    print(e)
    g = np.floor_divide(a, b)
    print(g)
    h = np.mod(a, b)
    print(h)
    j = np.power(a, b)
    print(j)



# import numpy as np
# input_line = input().split()
# shape1 = []
# input_line1 = input().split()
# shape2 = []
# input_line2 = input().split()
# shape3 = []
#
# for s in input_line:
#     shape1.append(int(s))
#
# for s in input_line1:
#     shape2.append(int(s))
#
# for s in input_line2:
#     shape3.append(int(s))
#
# x=np.array(shape2)
# a=x.reshape(shape1)
#
# y=np.array(shape3)
# b=y.reshape(shape1)
#
# c=np.add(a,b)
# print(c)
# d=np.subtract(a,b)
# print(d)
# e=np.multiply(a,b)
# print(e)
# g=np.floor_divide(a,b)
# print(g)
# h=np.mod(a,b)
# print(h)
# j=np.power(a,b)
# print(j)
