#ask the user to enter the names of three peaple they want to ivite to a party and store then
#in the list.ask the user if they want to add another after entering 3 names. if yes add that until they say no.
#print the final list.

print("THREE PARTY MEBMBERS NAME")
lst=[]
name1=input()
name2=input()
name3=input()
lst.extend([name1,name2,name3])
while True:
    ch = input("do you want to add more: yes/no: ")
    if ch=='yes':
        print("enter name")
        name=input()
        lst.append(name)
    else:
        break
print(lst)
print("welcome to the party")
for i in lst:
    print(i)