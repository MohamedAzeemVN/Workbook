#create a list of six school sub, ask the user which of those sub they dont like, delete
#the sub they have chosen from the list before you display the list again.

lst=['maths','science','social science','malayalam','hindi','english']
print(lst)
while True:
    ch=input("do you want to remove sub yes/no :")
    if ch=="yes":
        a=input("enter sub you dont like\n")
        lst.remove(a)
    else:
        break
print(lst)