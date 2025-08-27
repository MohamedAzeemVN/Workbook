
#1.length  - len()  -- uses to check the length of string
    # s="Luminar tech"
    # print(len(s))
#2.count  -- uses to count a particular charecter in the string
s="mohamed azeem"
print(s.count('a'))

#3.index  - uses to get the index position in the string.
a="Luminar tech"
print(a.index('i'))

#4.title - every first letter in the word inside the string will print in capital letter
b="hi my name is azeem"
print(b.title())

#5.capitalize - only first letter inside the string will be printed in capital letters.
c="hello, i am a python devoloper"
print(c.capitalize())

#6.swapcase  - uses to swap all upper to lower case and viseversa.
d="swap CASE"
print(d.swapcase())

#7.lower -- uses to convert all lower case to upper case
e="Aisha MILU"
print(e.lower())

#8.upper -- uses to
f="lionel messi"
print(f.upper())

#9.isalpha - it check the string contains alphabets, and return true or false
h="cristaino ronaldo"  #return false because space is not an alphabet
print(h.isalpha())

#10. isalphanumeric- it check the string contains both number and alphabet anf returns true or false.
i="CR7"
print(i.isalnum())

#11. isdigit - it chcek the string have digits and returs true or false.
j="123456789o"
print(j.isdigit())

#12. replace - uses to replace a character or words.
k="python dev"
print(k.replace('dev','prog'))

#13. strip - uses to remove specrial characters only in the string.
l="#####DATA SCIENCE####"
print(l.strip('#'))

#13.1 rstrip - uses to remove special char on the right side of the word.
#13.2 lstrip - uses to remove special char on the left side of the word.
m="@@wakanada@@"
print(m.rstrip('@'))
print(m.lstrip('@'))