# 1 to 30
# print even and odd with respective to the number
# [(num,odd),(num,even)

# lst=[(i,'even') if i%2==0 else (i,'odd') for i in range(1,31)]
# print(lst)


# 1 to 50 range ,print
# 1 - 15 === small
# 16 -35 ===medium
# 36 -50 ===large

# lst=[(i,'small') if i<=15 else (i,'medium') if i>15 and i<=35 else (i,'large') for i in range(1,51)]
# print(lst)

# vowel count
# st=input("enter string: ")
# vowels="aeiouAEIOU"
# lst=len([i for i in st if i in vowels])
# print(lst)

# consonants count(non vowel)
st=input("enter string:")
vowels="aeiouAEIOU"
lst=[i for i in st if i not in vowels]
print(len(lst))