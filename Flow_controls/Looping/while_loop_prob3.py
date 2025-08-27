#reverse a number using while loop.

num=int(input("enter number: "))
rev=0
while num>0:
    d=num%10
    rev=rev*10+d        #formula for reversing num.
    num=num//10
print(rev)

