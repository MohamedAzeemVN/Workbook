#if (simple if)
# sytax for if
    #if condition:             full colon ':' means block of statement
        #statement

#eg voting
# age=int(input("enter your age: "))
# if age>=18:
#     print("you are eligible for voting")


#
# #WAP to check a given number is positive number
# num1=int(input("enter a numerical value:"))
# if num1>0:
#     print("Entered value is a positive number!!!\n\n")
#
# #WAP to check a given number is greater than 100.
# num2=int(input("Enter a numerical value: "))
# if num2>100:
#     print("Entered value is greater than 100!!!!")

#WAP to check a number is greater and 100 and less than 200.
num=int(input("enter a numerical value: "))
if num>100 and num<200:
    print(f"{num} is between 100 and 200")