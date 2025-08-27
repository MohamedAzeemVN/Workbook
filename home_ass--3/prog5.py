# Write a Python program that takes two integers: start and end. Then, using a for
# loop, print all numbers from start to end (inclusive), but:
# Print "Fizz" instead of numbers divisible by 3
# Print "Buzz" instead of numbers divisible by 5
# Print "FizzBuzz" instead of numbers divisible by both 3 and 5

start=int(input("lower limit :"))
end=int(input("upper limit: "))
for i in range(start,end+1):
    if i%3==0 and i%5==0:
        print("FizzBuzz")
    elif i%5==0:
        print("Buzz")
    elif i%3==0:
        print("Fizz")
    else:
        print(i)
