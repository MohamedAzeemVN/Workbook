# GCD of 2 numbers
a=int(input("num1: "))
b=int(input("num2: "))
gcd=0
for i in range(1,min(a,b)+1):
    if a%i==0 and b%i==0:
        gcd=i
print(gcd)
