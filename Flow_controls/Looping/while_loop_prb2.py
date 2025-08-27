# collect all the digits from a given number.
# n=int(input("enter number: "))
# while n>0:
#     d=n%10
#     print("digit:",d)
#
#    n=n//10


# find the sum of a digits of a given number:
n=int(input("enter num: "))
sum=0
while n>0:
    d=n%10
    sum=sum+d
    n//=10
print("total sum =",sum)