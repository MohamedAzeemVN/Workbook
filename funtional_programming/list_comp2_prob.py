#print odd num from 1 to 30
lst=[i for i in range(1,31) if i%2!=0]
print(lst)

#1 to 20, print divisible by 5.
lst=[i for i in range(1,21) if i%5==0]
print(lst)

# 1 to 20 range odd numbers cube.
lst=[(i,i**3) for i in range(1,21) if i%2!=0]
print(lst)

# 10 to 20 range even numbers sum.
lst=[i for i in range(10,31) if i%2==0]
print("sum=",sum(lst))

# 1 to 50 range, divisible by 2 and 5
lst=[i for i in range(1,51) if i%2==0 and i%5==0]
print(lst)