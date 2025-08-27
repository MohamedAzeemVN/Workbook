# Find the count of vowels in a given string

st=input("Enter string: ")
vowels='AEIOUaeiou'
count=0
for i in st:
    if i in vowels:
        count+=1
print(f"no of vowels in {st}= {count}")

