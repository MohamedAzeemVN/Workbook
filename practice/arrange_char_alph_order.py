# arrange all char in a given string in alp order.
lst=[]
st=input("Enter string:")
a=st.upper()
for i in a:
    if i==' ':
        continue
    else:
        lst.append(i)
lst.sort()
print(lst)