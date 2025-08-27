# 3. Write a Python program to check if a given positive integer is a Harshad (or Niven) number.
# ( A number is considered a Harshad number if it is divisible by the sum of its digits.)
# Example:
# Input: 18
# Output: 18 is a Harshad number.
# Input: 19
# Output: 19 is not a Harshad number

num=int(input("enter a number: "))
digit_sum=0
temp=num
while temp>0:
    a=temp%10
    digit_sum+=a
    temp=temp//10
if num%digit_sum==0:
    print(num,"is a harshad number")
else:
    print(num,"is not a harshad number")



