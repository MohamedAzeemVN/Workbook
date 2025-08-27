#print lower to upper num input from user.****************************
#
# lower=int(input("enter lower limit: "))
# upper=int(input("enter upper limit: "))
# for num in range(lower,upper+1):
#     print(num)
#
#print 30 to 1*************************************************************
# for i in range(30,0,-1):
#     print(i)

#print upper to lower num input from user.*************************************
# lower=int(input("enter lower limit: "))
# upper=int(input("enter upper limit: "))
# for num in range(upper,lower-1,-1):
#     print(num)


# find the factorial of a given number using for loop and while loop.
num=int(input("enter num: "))
a=num
mul=1
while num>0:
    mul=mul*num
    num-=1
print(f"factorial of {a} is {mul}")

# num=int(input("enter num: "))
# a=num
# mul=1
# for num in range(num,0,-1):
#     mul=mul*num
# print(f"factorial of {a} is {mul}")

