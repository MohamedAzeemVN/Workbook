#print even num of 1 to 50 in another list.

lst1=[]
lst2=[]
for i in range(1,51):
    lst1.append(i)
for j in lst1:
    if j%2==0:
        lst2.append(j)
print(lst1)
print(lst2)