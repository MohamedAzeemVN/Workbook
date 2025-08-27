#there are 3 operations.
    # Union
    # Intersections
    #

#1.Union- uses to combine 2 sets.
# st1={5,55,555,5555,1,2}
# st2={6,66,666,6666,1,2}
# st3=st1.union(st2)
# print(st3)

#2.Intersections - uses to get commen elements fro the set.
# print(st1.intersection(st2))

#3. difference - uses to remove values from the other set.
# print(st1.difference(st2))

st1={5,4,3,2,1,11}
st2={5,6,7,8,9,11,10}
print(st1.difference(st2))
print(st2.difference(st1))
print(st1.union(st2))
print(st2.union(st1))
print(st1.intersection(st2))
print(st2.intersection(st1))
