#print a new list of mutliple of 3 from a given list.

lst=[12,8,9,3,5,7,6,19,25,15]
new_list=[]
for i in lst:
    if i%3==0:
        new_list.append(i)
print(new_list)