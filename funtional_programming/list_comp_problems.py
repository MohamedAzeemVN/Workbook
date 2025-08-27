# 1. create a list [1-1000] elements.
# lst=[i for i in range(1,1001)]
# print(lst)

#5.count no of spaces in the string
# string="Python makes it easy to write powerful and readable code quickly"
# lst=len([i for i in string if i==' '])
# print("no of space=",lst)

#6.find total number of vowels in a string
# string="Python makes it easy to write powerful and readable code quickly"
# vowels='aeiouAEIOU'
# lst=len([i for i in string if i in vowels])
# print("no of vowels=",lst)

#7.find all word in a string that are less than 4 letters.
string="Python makes it easy to write powerful and readable code quickly"
st_lst=string.split()
lst=[i for i in st_lst if len(i)<4]
print(lst)