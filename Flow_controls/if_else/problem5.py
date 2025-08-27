# WAP to find largest amoung 3 numbers using nested if.

num1=int(input("enter number1: "))
num2=int(input("enter number2: "))
num3=int(input("enter number3: "))
if num1>=num2 and num1>=num3:
    if num1==num2==num3:
        print(f"{num1}={num2}={num3}")
    else:
        print(f"{num1} is the greatest amoung {num1},{num2},{num3}")
elif num2>num1 and num2>num3:
    print(f"{num2} is the greatest amoung {num1},{num2},{num3}")
else:
    print(f"{num3} is the greatest amoung {num1},{num2},{num3}")