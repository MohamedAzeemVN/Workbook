#check whether a given number is armstrong or not.
num=int(input("enter number: "))
# l=str(num)
# a=len(l)
s=0
temp=num
temp1=num
count=0
while temp1>0:
    temp1//=10          #to find how many digits in n
    count+=1
while temp>0:
    d=temp%10           #to find last digit of n
    s=s+(d**count)
    temp//=10           #to remove last digit
if s==num:
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number")