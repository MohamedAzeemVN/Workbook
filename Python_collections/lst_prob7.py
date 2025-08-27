#1 to 50
# find lst, even _list, odd_list, sum of lst, sum of even list, sum of odd list.

lst=[]
even_lst=[]
odd_lst=[]
for i in range(1,51):
    lst.append(i)
print(lst)
print(sum(lst))

for j in lst:
    if j%2==0:
        even_lst.append(j)
    else:
        odd_lst.append(j)
print(even_lst)
print(sum(even_lst))
print(odd_lst)
print(sum(odd_lst))