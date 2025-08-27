

##celsius to farenhiet prog
#far=cel*(9/5)+32-----formular

# cel=int(input('Enter tempetature in celsuis: '))
# far=cel*(9/5)+32
# print("temperature in faranhiet is: ",round(far,2))             #round function is used for
#                                                                 # rounding the decimal digits..so output will stop on 2nd decimal value.

# num = int(input("enter numerical value: "))
# if num % 2 != 0:
#     print("Wierd")
# else:
#     if num >= 2 and num <= 5:
#         print("Not Wierd")
#     elif num >= 6 and num <= 20:
#         print("Wierd:")
#     else:
#         print("Not Wierd:")

# year = int(input())
# if year % 4 == 0:
#     if year % 100 != 0 or year%400==0:
#         print("LEAP YEAR")
#     else:
#         print("NOT A LEAP YEAR")
# else:
#     print("NOT A LEAP YEAR")


n = int(input())
for i in range(1,n):
    for j in range(0,i):
        print(i,end="")
    print()

