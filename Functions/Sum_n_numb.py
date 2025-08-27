#WAP to find sum of n numbers.

def add(n):
    sum=0
    for i in range(1,n+1):
        sum+=i
    print(sum)
add(10)

def addi(num):
    sum1=0
    for j in range(1,num+1):
        sum1+=j
    return sum1
print(addi(5))