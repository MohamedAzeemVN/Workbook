f=open('numbers','r')
lst=[]
for i in f:
    lst.append(i.strip('\n'))
print(lst)
s=0
for j in lst:
   s+=int(j)
print("sum of list=",s)