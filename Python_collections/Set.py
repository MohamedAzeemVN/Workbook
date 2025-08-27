#SET

#1. How to define.
        # u define using {} or  set()
        # syntax
        # st={}             # in this case it saves as dict data type, so we cannot create empty set like this
        # print(type(st))
        # st=set()          # for creating empty set we have to use set()

#2. hetro or not
        # set is hetrogeneous data, all data types are supported.

#3 Insertion order preserved or not.
        # in set, insertion order is not preserved, it does not print in the same order as what we give.

#4 Duplicates allowed or not.
        # in set, duplicates are not allowed.
#eg:
# st={3,5,7,True,False,'Python',3.3,7,0}
# print(st)

#5 Mutable or not.
    # set is mutable.
    # eg):
# st={1,2,3,4,5,1,3}
# print(sum(st),len(st),max(st),min(st))

# method of sets.
#1. add()
    # to add an element we use add().
    # eg:
    # st={5,6,2,4,1,2}
    # st.add(10.33)           # at a time only one element is added.
    # print(st)

#2.update()
    # to add multiple elements we use update()
    # st={3,5,5.6,10,11}
    # st.update([True,'Python',55])
    # print(st)

#3.remove()
    # to remove an element from the set
    # st={1,2,3,4,5}
    # st.remove(5)
    # print(st)
    # in remove() error will occur if we try to remove an element which is not in the set.

#4. discard()
    # it is also used to remove an element from the set. only diff error will not happen when we try to eliminate
    # an element which is not in the set
    #st.discard(55)

