#calculator using function

def add():
    num1=int(input("enter num1:"))
    num2=int(input("enter num2:"))
    print(f"    {num1}+{num2}={num1+num2}")
def sub():
    num1 = int(input("enter num1:"))
    num2 = int(input("enter num2:"))
    print(f"    {num1}-{num2}={num1-num2}")
def pdt():
    num1 = int(input("enter num1:"))
    num2 = int(input("enter num2:"))
    print(f"    {num1}x{num2}={num1*num2}")
def div():
    num1 = int(input("enter num1:"))
    num2 = int(input("enter num2:"))
    if num2>0:
        print(f"    {num1}/{num2}={num1/num2}")
    else:
        print("     invalid input")
while True:
    print("***************MENU*******************")
    print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")
    cho=int(input("ENTER YOUR CHOICE: "))
    if cho>5:
        print("\nxxxx Wrong Choice xxxx\n")
    elif cho==1:
        add()
    elif cho==2:
        sub()
    elif cho==3:
        pdt()
    elif cho==4:
        div()
    else:
        break
