#check if given string is pallindrom or not.
# st=input("enter a word to check whether it is pallindrom or not:")
# pallindrom=""
# for i in range(1,len(st)+1):
#     pallindrom+=st[-i]
# print(pallindrom)
# if st==pallindrom:
#     print(st,"is a pallindrom")
# else:
#     print(st,"not a pallindrom")

st=input("enter a word to check whether it is pallindrom or not:")
rev=st[::-1]
print(rev)
if rev==st:
    print(st, "is a pallindrom")
else:
    print(st,"not a pallindrom")
