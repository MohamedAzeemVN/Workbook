#print 1 to 100 in a empty list..
lst=[]
for i in range(1,101):
    #lst.append(i)
    lst.extend([i])
print(lst)