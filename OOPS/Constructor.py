#contructor----while creating object, we can pass values at the same time.
class Person:
    def __init__(self,fname,lname,age):
        self.fname=fname
        self.lname=lname
        self.age=age
    def printvalue(self):
        print(self.fname,self.lname,self.age)

pers1=Person('Aisha','Milu',25)
pers1.printvalue()


