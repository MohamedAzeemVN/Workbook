# word count..----prob

line= "cat hat rat cat rat cat rat hat hat rat"
words=line.split()
print(words)
dic={}
# c_count=0
# r_count=0
# h_count=0
# for i in words:
#     if i=="cat":
#         c_count+=1
#         dic[i]=c_count
#     elif i=="rat":
#         r_count+=1
#         dic[i]=r_count
#     elif i=="hat":
#         h_count+=1
#         dic[i]=h_count
# for j in dic:
#     print(j,":",dic[j])
for i in words:
    if i in dic:
        dic[i]+=1
    else:
        dic[i]=1
for j in dic:
   print(j,":",dic[j])





