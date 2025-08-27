#append and Extend:

#append-- used to add an additional element in a list,
#         but major drawback in append is only one element can be added at a time

#Syntax
#var_name.append(value)

#eg
# lst=[3,45,77]
# lst.append(100)
# lst.append(True)
# print(lst)

#Extend -- uses to add multiple values in the list.
#Syntax
#varname.extend([values])
#eg
lst=[]
lst.extend([1,3,15,False])
print(lst)