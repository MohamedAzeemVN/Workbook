#WAP that asks the user for thier age and citizenship status(yes or no), if the user is 18 or older,
#check if they are a citizen.if both condition are true, print 'eligible to vote', othervise print'not eligible'

citizen=input("are you an indian citizen (yes/no):" )
if citizen=='yes' or citizen=="Yes" or citizen=="YES":
    age = int(input("enter your age:"))
    if age>=18:
        print("you are eligible for voting")
    else:
        print("you are not eligible for voting")
else:
    print("you are not a citizen")


