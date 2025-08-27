#how to define.
    # uses {}
    # dic={}---is an empty dictionary.
    # the value stored inside the dict is paired
    # syntax---
    #     dict = {key:value} ----- key should always be in ''

#dictionary is hetro data.- all datatypes are allowed.

#insertion order is preserved.

#duplicates are not allowed for key but duplicate value is allowed.
#eg)
# dict={'id':101,'F_name':"Azeem",'L_name':"Milz",'age':29,'age':24,'ages':24,'prof':"It prof"}
# print(dict)

# dictionary is mutable.
    # syntax --- for printing a value from dict
    # var_name[key_name]

# eg)
dict={'id':101,'F_name':"Azeem",'L_name':"Milz",'age':29,'age':24,'ages':24,'prof':"It prof"}
print(dict['F_name'])

#HOW TO CHANGE
dict['F_name']="Mohamed"
dict['L_name']="Azeem"
dict['prof']="Python"
print(dict)

#to add an extra key
dict['sal']=10000
print(dict)

##
dict['sal']+=10000
print(dict)


print('age' in dict)       # to check whether key is there in dict.
print('place' in dict)

