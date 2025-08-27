f=open('Fruites','r')
f1=open('Fruites_without_apple','w')
for i in f:
    if i not in "Apple\n":
        f1.write(i)

