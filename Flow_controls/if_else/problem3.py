# ask the user for three angles, if the angle sums to 180, check further
# if all angles are equal----print equatarial traingle
# if two angles are equal----print Isosceles trriangle
# else----print "scalene triangle
# if sum isnt 180, print not a triangle

print("enter angles of a triangle below: ")
angle1=int(input("angle 1: "))
angle2=int(input("angle 2: "))
angle3=int(input("angle 3: "))
if angle1+angle2+angle3!=180:
    print("not a traingle")
else:
    if angle1==angle2==angle3:

        print("it is an equatorial triangle")
    elif angle1==angle2 or angle1==angle3 or angle3==angle2:
        print("it is an Isosceles triangle")
    else:
        print("it is a Scalane triangle")