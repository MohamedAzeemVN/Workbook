# print the most repeated word in string

str=input("enter a sentence:")
lst=str.split()
dic={}
print(lst)
for i in lst:
    if i in dic:
        dic[i]+=1
    else:
        dic[i]=1
most_repeated = max(dic, key=dic.get)
print(most_repeated," = ",dic[most_repeated])