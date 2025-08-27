# nested if is used when we use if else condition inside
# if another if codnition:
#1 type
#if cond:
#   if cond:
#       statement
#   else:
#       statement
#else:
#    statement


#2 type
#if cond:
#    statement
#else:
#   if cond:
#        statement
#    else:
#        statement

#3 type
# if cond:
#   if cond:
#       statement
#   else:
#       statement
# else:
#   if cond:
#        statement
#    else:
#        statement

#WAP TO CHECK A NUM IS -ve,+ve or zero.

n=int(input("enter num: "))
if n>=0:
    if n==0:
        print("zero")
    else:
        print("+ve")
else:
    print("-ve")

