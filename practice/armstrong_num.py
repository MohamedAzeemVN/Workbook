# 7.Check the given number is Armstrong or not(it may contain any number of digits).

num=int(input("enter num: "))
temp=num
length=len(str(num))
arm=0
while temp>0:
    digit=temp%10
    arm+=digit**length
    temp=temp//10

if arm==num:
    print(num,"is an armstrong number")
else:
    print(num,"not an armstrong number")

