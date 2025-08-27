# A number is called perfect if the sum of proper divisors of that number is equal to the
# number. For example 28 is perfect number, since 1+2+4+7+14=28. Write a program
# to print all the perfect numbers in a given range.

lower=int(input("enter lower limit: "))
upper=int(input("enter upper limit: "))
print("PERFECT NUMBERS FROM",lower,"to",upper,"ARE")
for i in range(lower,upper):
    sum=0
    for j in range(1,i):
        if i%j==0:
            sum+=j
    if i==sum:
        print(i)


