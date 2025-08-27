# nested list
# syntax
# var_name=[[first list],sec list,3rd list] and so on

# eg:
# lst1=[[1,2,3],[4,5,6],[7,8,9],1,2]
# for i in lst1:
#     print(i)


#emp id,f_name,l_name,age,prof,salary
lst=[[123,"Mohamed","Azeem",29,"Data Analyst",100000],
     [321,"Aisha","Milu",24,"Python",125000],
     [555,"Narendra","Modi",30,"Big Data",660000],
     [741,"Rahul","Gandhi",22,"Python",1000000],
     [101,"Sachin","Tendulkar",25,"Python",99999999]]

# print full list
# for i in lst:
#     print(i)

# to print first name only.
# for i in lst:
#     print(i[1])

# to print full details age above 28
# for i in lst:
#     if i[3]>28:
#         print(i)

# print first name, last name ,age and prof of above 24
# for i in lst:
#     if i[3]>24:
#         print(i[1:5])
#         print([i[1],i[2],i[3],i[4]])

# PRINT FIST NAME, AGE, SALRAY FOR PROF PYTHON.
# for i in lst:
#     if i[4]=='Python':
#         print(i[1::2])

# PRINT FULL DETAILS FOR PROF PYTHON AND AGE ABOVE 23:
# for i in lst:
#     if i[3]>23 and i[4]=='Python':
#         print(i)

# print total salary of all emp in the list
# sum=0
# for i in lst:
#     sum+=i[5]
# print(sum)

