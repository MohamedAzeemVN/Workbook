# Check a given string is pangram or not


check='abcdefghijklmnopqrstuvwxyz'
st=input("enter a string: ")
st=st.lower()
letter=set()
for i in st:
    if i in check:
        letter.add(i)
print(letter)
if len(letter)==26:
    print(st,"is a pangram: ")
else:
    print(st,"not a pangram: ")
