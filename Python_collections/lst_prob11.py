#print power of list like first element**1, second element**2 like that.

lst=[2,2,2,2,2,2]
pow_lst=[]
j=1
for i in lst:
    pow_lst.append(i**j)
    j+=1
print(pow_lst)