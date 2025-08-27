# 1.insert()-- uses to add a value in whatever index position we need.
#syntax
    #var_name.insert(index no,value)

# lst=[5.3,15,35,75,'hello']
# lst.insert(3,True)  #in this in index pos 3 we add a value True
# print(lst)                         

# 2. Sort()---uses to sort the list in ascending and descending order.
# lst=[3,10,9,7,1,6]
# lst.sort()              #---list is updated in ascending order
# print(lst)
# lst.sort(reverse=True)  #--- list is updated in desc order
# print(lst)

#3.remove()--uses to remove element from the list.
# syntax
# var_name.remove(element)
# eg
# lst=[4,5,6,5,7]
# lst.remove(5)           #first value 5 in the list will be removed.
# print(lst)

#4. pop()----uses to remove element in the list.
# syntax
# var_name.pop()
# eg
lst=[1,2,3,4,5,6,6]
lst.pop()           #it if no index no is mentioned, then last element will be deleted.
print(lst)
lst.pop(3)          #value in index 3 will be deleted
print(lst)