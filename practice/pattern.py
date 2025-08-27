#10
#11 11
#12 12 12
#13 13 13 13

for i in range(10,14):
    for j in range(9,i):
        print(i,end=' ')
    print()


sum=1
for i in range(1,6):
    for j in range(5-i):
        print(" ",end='')
    for k in range(1,i+1):
        print(sum,end=" ")
        sum+=1
    print()


for i in range(1,6):
    for j in range(i,0,-1):
