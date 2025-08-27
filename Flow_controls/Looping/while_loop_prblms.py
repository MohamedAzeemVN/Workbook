#find the sum of 'n' numbers.

# num=int(input("enter number: "))
# i=1
# sum=0
# while i<=num:
#     sum=sum+i
#   #  print(sum)
#     i+=1
# print("total:",sum)

#find sum of all even numbers below 20.
# i=1
# sum=0
# while i<=20:
#     if i%2==0:
#         sum=sum+i
#     i+=1
# print(sum)

#find the sum of all even numbers and odd numbers below 100 including 100.
i=1
even_sum=0
odd_sum=0
while i<=100:
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
    i+=1
print ("even sum =",even_sum)
print ("odd sum =",odd_sum)