# write a prg to find the charecter that appears most number of times in a string
# example=="banana"===output- 'a' appears 3 times.

#
# st=input("Enter a string: ")
# lst=[]
# ind=[]
# for i in st:
#     lst.append(st.count(i))
#
# print(lst)
#
# st1=max(lst)
# index=lst.index(max(lst))
# most_char=st[index]
# print(f"most repeated letter in {st} is {most_char} appears {st1} times")
#
#

st = input("Enter a string: ")
max_count = 0
max_char = ''

for ch in st:
    count = 0
    for c in st:
        if c == ch:
            count += 1
    if count > max_count:
        max_count = count
        max_char = ch

print(f"'{max_char}' appears {max_count} times.")