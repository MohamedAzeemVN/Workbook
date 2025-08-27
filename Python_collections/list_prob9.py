#reverse the given list in new rev list

lst=[1,4,2,3,6,8,10]
rev=[]
for i in range(1,len(lst)+1):
        rev.append(lst[-i])
print(rev)
