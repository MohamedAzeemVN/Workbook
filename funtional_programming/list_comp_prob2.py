# 2. find all of the numbers from 1 -500 that are divisible by 7.
# lst=[i for i in range(1,501) if i%7==0]
# print(lst)

#3. find all of the numbers from 1-300 that have 3 in them.
# lst=[i for i in range(1,301) if '3' in str(i)]
# print(lst)

#4. list=['apple','orange','grapes'] convert to capital letters to ['APPLE',ORANGE',"
lst=['apple','orange','grapes']
new_lst=[i.upper() for i in lst if i=='apple' or i=='orange' or 'i==grapes']
print(new_lst)

