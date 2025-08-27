# Write a Python program that:Takes a string input from the user.Find and print the first
# character that does not repeat anywhere in the string.If all characters repeat, print
# "No unique character found"
# "ABBACDE"

st=input("enter a string: ")
for i in range(0,len(st)):
    w_count=st.count(st[i])
    if w_count==1:
        print(st[i])
        break
else:
    print("No unique character found")
