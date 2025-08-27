#age =25 - fname,lanem,age,phno

f=open('C:/Users/Jazeel/Downloads/sample.txt','r')  #we can also read an external file.
lst=[]
# for i in f:
#     lst=i.split()
#     if int(lst[3])==25:
#         print(lst[1:5])

#age above 28,fname, lname,age
print("age above 28")
for i in f:
    lst=i.split()
    age=int(lst[3])
    if age>=28:
        print(lst[1:4])

#chennai employees details -- fname,lname,age,phno
lst1=[]
print("loc = chennai")
for j in f:
    lst1=j.split()
    if lst1[-1]=="Chennai":
        print(lst1[1:5])

#age above 23 and loc chennai--fname,lname,age


# n=int(input())
# dic={}
# for i in range(1,n+1):
#     a,b=input(),input()
#     dic[i]=i
#     print(dic)