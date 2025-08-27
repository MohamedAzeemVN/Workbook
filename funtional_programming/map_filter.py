# map  ---  we use map when we need simultanianus values of all data
# syntax
# var_name=list(map(function,iterable))

# filter-   we filter based on the condition what we need and extract teh data
# syntax
# var_name=list(filter(function,iterable))

# mapping square numbers----normal code of finding square of a number in the list
# lst=[1,2,3,4,5,6,7,8,9,10]
# lst1=[]
# for i in lst:
#     lst1.append(i**2)
# print(lst1)

#code by using map fun----
# lst=[1,2,3,4,5,6,7,8,9,10]
# def square(num):
#     return num**2
# f=list(map(square,lst))
# print(f)

#we can also do using lambda
lst=[1,2,3,4,5,6,7,8,9,10]
f=list(map(lambda num:num**2,lst))
print(f)

#filtering even number--normal code of print even numbers in the list.
# num=[1,2,3,4,5,6,7,8,9,10]
# even=[]
# for i in num:
#     if i%2==0:
#         even.append(i)
# print(even)

#code by using filter..
num=[1,2,3,4,5,6,7,8,9,10]
even=list(filter(lambda num:num%2==0,lst))
print(even)