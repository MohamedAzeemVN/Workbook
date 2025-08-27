#CHECK A GIVEN NUM PALLINDROM OR NOT

num=int(input("enter a num: "))
temp=num
s=''
while temp>0:
    digit=temp%10
    s=s+str(digit)
    temp=temp//10
print(s)
if s==str(num):
    print(num,"is a pallindrom")
else:
    print(num,"is not a pallindrom")