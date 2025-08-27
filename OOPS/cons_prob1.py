# Write a Python function named sort_words that takes a string of words as input.
# The function should first remove all the whitespaces from the string.
# Then, it should extract all the individual letters, remove any duplicate letters,
# and sort the remaining letters in alphabetical order. Finally, the function should return these sorted,
# unique letters as a list, with each letter appearing only once. For example,
# if the input is 'love life', the function should return ['e', 'f', 'i', 'l', 'o', 'v'].


def sort_words():
    set_word=set()
    st=input("enter string: ")
    newst=st.replace(' ','')
    newst=newst.lower()
    print(newst)
    for i in range(len(newst)):
        set_word.add(newst[i])
    # print(set_word)
    lst=sorted(list(set_word))
    print(lst)
sort_words()
