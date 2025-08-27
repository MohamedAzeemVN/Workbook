#find the count multiples of 7 in the given range

lower=int(input("lower limit: "))
upper=int(input("upper limit: "))
count=0
for i in range(lower,upper+1):
    if i%7==0:
        count+=1
print(f'multiple of 7 from {lower} to {upper} are: {count}')