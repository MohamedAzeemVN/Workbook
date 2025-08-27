# count the vowels in a string
def vowel_count(n):
    vowel="AEIOUaeiou"
    count=0
    for i in n:
        if i in vowel:
            count+=1
    return count
print("no of vowels =",vowel_count("hi my name is Azeem"))