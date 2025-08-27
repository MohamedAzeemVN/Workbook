# n=int(input("enter number"))
# flag=False
# for i in range(2,n):
#     if n%2==0:
#         flag=True
#         break
# if flag==True:
#     print(n,"is not a prime number")
# else:
#     print(n,"is prime number")
#
# #WAP to print the prime number b/w 1 to n.
# n=int(input("Enter number: "))
# count=2
# print(f"prime numbers until {n} are: ")
# while count<=n:
#     flag=False
#     for i in range(2,int(count**0.5)+1):
#         if count%i==0:
#             flag=True
#             break
#     if flag == True:
#         print(end="")
#     else:
#          print(count,end=" ")
#     count=count+1

#WAP to print the first n fibonacci sequence.
# n=int(input("Enter number:"))
# i=0
# j=1
# count=0
# while count<n:
#    print(i,end=" ")
#    i,j=j,i+j
#    count+=1



#Find the nth fibonacci number.
# n=int(input("enter num: "))
# a=0
# b=1
# if n==0:
#     print(f"{n}th fibonacci seq number is {a}")
# elif n==1:
#     print(f"{n}st fibonacci seq number is {b}")
# else:
#     for i in range(2,n+1):
#         a,b=b,a+b
#     print(f"{n}th fibonacci seq number is {b}")
#
#
#     print(i+1,end=" ")

count=2
while count<=50:
    flag=False
    for i in range(2,int(count**0.5)+1):
        if count%i==0:
            flag=True
            break
    if flag==False:
        print(count,end=" ")
    count+=1
