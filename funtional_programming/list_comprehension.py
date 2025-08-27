# list_comprehension
#         to reduce line of code--
# Syntax
# var_name= [expression for item in iterable if condition].

##3 methods
# 1. Range of elements added to a list.
# 2. Range of elements added to a list with a condition.
# 3. Range of elements added to a list with more than one condition.

### 1st method---------------------------------------------------------------------------------------------------
# range of elements added to a list
# syntax
# var_name=[ "what to be printed" range]
# example                                           # NORMAL METHOD
lst=[i for i in range(1,11)]                        # lst=[]
print(lst)                                          # for i in range(1,11):
                                                    #     lst.append(i)

### 2nd method-------------------------------------------------------------------------------------------------
# range of elements added to list on one condition.
# syntax
# var_name=['what to be printed' range if condition]
# example of printing list from range 1 to 50
lst=[i for i in range(1,51) if i%2==0]
print(lst)

### 3rd method\-------------------------------------------------------------------------------------------------
# range of elements added to list with more than one condition.
# syntax of 2 conditions.
# var_name=[print1 if condition1 else print2 range]

# syntax of more than 2 conditions.
# var_name=[print1 if condition1 else print2 if condition2 else print3 range]
        ### we can give as many else as per the condition we need ###
            #****************************************************#
#example to print even square and odd cube from 1-50 range
lst=[(i,i**2) if i%2==0 else (i,i**3) for i in range(1,51)]
print(lst)



