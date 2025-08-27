# largest armstrong number in a given range:
lower=int(input("lower: "))
upper=int(input("upper: "))
largest=0
lst=[]
for i in range(lower,upper+1):
    arm=0
    length=len(str(i))
    temp=i
    while temp>0:
        dig=temp%10
        arm+=dig**length
        temp=temp//10
    if arm==i:
        lst.append(i)
print(lst)
print(max(lst))

