# WAP from the user, checks whether the number is +ve. if is +ve, further check  if is odd or oven.

num=int(input("enter a numerical value: "))
if num<=0:
    if num==0:
        print("entered value is zero")
    else:
        print("-ve number")
else:
    if num%2==0:
        print(f"{num} is even number")
    else:
        print(f"{num} is odd number")
