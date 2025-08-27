f=open('chelsea','r')
lst=[]
for i in f:
    lst+=i.split()
print(lst)
dic={}
for c in lst:
    if c not in dic:
        dic[c]=1
    else:
        dic[c]+=1
print(dic)