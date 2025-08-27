while True:
    print("\n**********menu*******")
    print(f"1.Addition\n2.Subtraction\n3.Multiplication\n4.Divistion\n5.Exit")
    ch=int(input("Enter your choice:"))
    a=int(input("enter num1:"))
    b=int(input("enter num2:"))
    if ch==1:
        print(f"********result**********\n{a}+{b}={a+b}")
    elif ch==2:
        print(f"************************\n{a}-{b}={a-b}")
    elif ch==3:
        print(f"************************\n{a}*{b}={a*b}")
    elif ch==4:
        print(f"************************\n{a}/{b}={a/b}")
    elif ch==5:
        break
    else:
        print("wrong choice")