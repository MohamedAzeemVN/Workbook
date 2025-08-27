#13 each age group count
# cust=open('C:/Users/Jazeel/Downloads/customer1.txt','r')
# lst=[]
# dic={}
# for i in cust:
#     lst=i.rstrip('\n').split(',')
#     age=int(lst[3])
#     if age not in dic:
#         dic[age]=1
#     else:
#         dic[age]+=1
# print(dic)

#12 each prof count
# cust=open('C:/Users/Jazeel/Downloads/customer1.txt','r')
# lst=[]
# dic={}
# for i in cust:
#     lst=i.rstrip('\n').split(',')
#     prof=lst[4]
#     if prof not in dic:
#         dic[prof]=1
#     else:
#         dic[prof]+=1
# print(dic)

#11 each loc count
cust=open('C:/Users/Jazeel/Downloads/customer1.txt','r')
lst=[]
dic={}
for i in cust:
    lst=i.rstrip('\n').split(',')
    loc=lst[-1]
    if loc not in dic:
        dic[loc]=1
    else:
        dic[loc]+=1
print(dic)
