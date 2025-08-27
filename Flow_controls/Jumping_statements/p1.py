#jumping statements
#3 TYPES
    #1.BREAK------------USE TO EXIT FROM THE LOOP
    #2.CONTINUE-------- USE TO SKIP ONE PARTICULAR ELEMENT/CONDITION INSIDE THE LOOP
    #3.PASS ------------USES NOTHING AND EXECUTE THE FULL LOOP.

#XAMPLE OF BREAK
# for i in range(1,50):
#     if i==25:           #SO LOOP WILL BE EXITED WHEN i=25
#         break
#     print(i,end=" ")

#EXAMPLE FOR CONTINUE
# for i in range(1,10):      #so when i =4, for loop will skip to next step.
#     if i==4:
#         continue
#     print(i,end=" ")
#
#EXAMPLE FOR PASS.
for i in range(1,10):
    if i==7:                #so when i =7, it still execute the for loop.
        pass
    print(i,end=" ")