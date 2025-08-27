#slicing- used to slice a certian part from the list using index_range.
#SYNTAX
#        var_name[start indexno:stop indexno:step]

lst = [3,6,9,1,2,5,7,10,15,20,25,30,35]
#in no:1 2 3 4 5 6 7 8   9  10 11 12 13
print(lst[5:10])    # when we use stop value always do +1 of what index we need.
print(lst[4:])      # in this it print form starting index pos 4 to all the to the end
print(lst[:7])      # in this staring pos is 0 and print all the way to index pos 6
print(lst[:])       # in this full list will be printed.
print(lst[::2])     # in this list will be printed after skipping the step value
print(lst[:5:2])    # it prints from 0 to index pos 5 skipping step value
print(lst[3::2])    # it prints 3 to all the way to end skipping step value 2
