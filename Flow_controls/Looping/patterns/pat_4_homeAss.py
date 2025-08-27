#####################prb1#############################
#0 1 2 3 4 5
#0 1 2 3 4
#0 1 2 3
#0 1 2
#0 1

# for i in range(6,0,-1):
#     if i>1:
#         for j in range(0,i):
#             print(j,end=" ")
#         print()


######################prb2#############################
#0
#0 1
#0 2 4
#0 3 6 9
# for i in range(0,4):
#     for j in range(0,i+1,1):
#         print(j*i,end=" ")
#     print()

######################prb3###############################
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15
sum=1
for i in range (1,6):
    for j in range(1,i+1):
        print(sum,end=" ")
        sum+=1
    print()


########################prb4###############################
#1 2 3 4 5
#2 2 3 4 5
#3 3 3 4 5
#4 4 4 4 5
#5 5 5 5 5
# for i in range(1,6):
#     print(i,end=" ")
#     for j in range(1,5):
#         if i<=j:
#             print(j+1,end=" ")
#         else
#             print(i,end=" ")
#     print()

#######################pbl5#######################################
#1
#2 1
#3 2 1
#4 3 2 1
#5 4 3 2 1
# for i in range(1,6):
#     for j in range(i,0,-1):
#         print(j,end=" ")
#     print()