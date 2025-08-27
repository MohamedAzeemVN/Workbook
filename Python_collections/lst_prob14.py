# read a value form the user and check if the value is there in list or not,
# if true print element found or element not found

lst=[1,2,3,4,5,6,7,8,9,10]
num=int(input("enter a num: "))
if num in lst:
    print("element found")
else:
    print("element not found")

flag=False
for i in lst:
    if num == i:
        flag=True
        break
if flag==True:
    print("element found")
else:
    print("element not found")
