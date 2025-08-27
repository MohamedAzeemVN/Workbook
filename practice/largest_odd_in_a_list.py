# find the largest odd in given list.
lst=[10,98,4,9,7,3,96,45,1,2,77,1,4,5,10,11]
lst.sort(reverse=True)
print(lst)
i=0
while i<len(lst):
    if lst[i]%2!=0:
        print("largest odd number is",lst[i])
        break
    i+=1


