#if elif else
#use when there is more than 1 condition.

#sytax
#if condition:
    #statement1
#elif condition:
    #statement2
#elif condition:            note: we can us as many elif condition as we want.
    #statement3
#else:
    #statement4

#1)WAP to check a num is +ve or -ve and print zero if the output is zero
# num=int(input("enter num:"))
# if num>0:
#     print(num, "is +ve number")
# elif num<0:
#     print(num,"is -ve number")
# else:
#     print("the number you entered is 0")

#2)wap to check a given number is greater than 100, less than 100 or equal to 100.
# num1=int(input("enter a number: "))
# if num1>100:
#     print(num1, "is greater than 100")
# elif num1==100:
#     print(num1,"= 100")
# else:
#     print(num1,"is less than 100")

#3)WAP to find a largent amoung two numbers print equal if two numbers are same.
num1=int(input("enter num1:"))
num2=int(input("enter num2:"))
if num1>num2:
    print(f"{num1}>{num2}")
elif num1==num2:
    print(f"{num1}={num2}")
else:
    print(f"{num1}<{num2}")