#grade:
#5 sub mark read from user and print as per below percentage grade.
# 80 and above----grade A
# 70 and to 80---- grade B
# 60 and to 70 -----grade C
# less than 60--- grade F

sub1=int(input("enter ur sub1 mark out of 100:"))
sub2=int(input("enter ur sub2 mark out of 100:"))
sub3=int(input("enter ur sub3 mark out of 100:"))
sub4=int(input("enter ur sub4 mark out of 100:"))
sub5=int(input("enter ur sub5 mark out of 100:"))
total=sub1+sub2+sub3+sub4+sub5
print("\nur total mark is",total)
per=(total/500)*100
print(f"u have {per}%")
if per>=80:
    print("u are grade A")
elif per>=70 and per<80:
    print("u are grade B")
elif per>=60 and per<70:
    print("u are grade C")
else:
    print("u are grade F")

