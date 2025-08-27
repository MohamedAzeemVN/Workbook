#find cube of each numbers.
# lst=[1,2,3,4,5,6,7,8]
# cube=list(map(lambda num:num**3,lst))
# print(cube)

#collect the odd numbers and find the square of odd numbers.
lst=[1,2,3,4,5,6,7,8,9,10]
odd=list(filter(lambda num:num%2!=0,lst))
print(odd)
odd_sq=list(map(lambda num1:num1**2,odd))
print(odd_sq)