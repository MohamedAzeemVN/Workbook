#Pattern###############################
#1 1 1 1 1
#2 2 2 2
#3 3 3
#4 4
#5
# for i in range(1,6):
#     for j in range(5,i-1,-1):       #for j in range(i,6): is also possible
#         print(i,end=" ")
#     print()

####################
#* * *
#* * *
#* * *
# for i in range(1,4):
#     for j in range(1,4):
#         print("*",end=" ")
#     print()

#########################################
#* * * * *
#* * * * *
#* * * * *
#* * * * *
# for i in range(1,5):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()

#########################################
# *
# * *
# * * *
# * * * *
# * * * * *
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()