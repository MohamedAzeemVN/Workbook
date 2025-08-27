n = int(input())
i=1
lst=[]
while i<=n:
    lst.append((
        input("Name="),
        int(input("class=")),
        int(input("id=")),
        int(input("Marks="))
    ))
    i+=1
for j in lst:
    print("Name=\n",lst[1],end="\n")
