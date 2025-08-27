# print all fibnacci number below n in reverse order.
lst=[]
i=0
j=1
n=int(input("enter num: "))
while i<n:
    lst.append(i)
    i,j=j,j+i
lst.sort(reverse=True)
print(lst)
