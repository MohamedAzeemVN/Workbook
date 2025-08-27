class Person:
    def setvalue(self,fname,lname,age,loc):
        self.fname=fname
        self.lname=lname
        self.age=age
        self.loc=loc
    def printvalue(self):
        print(self.fname,self.lname,self.age,self.loc)
person1=Person()
person1.setvalue('mohamed','azeem','30','kochi')
person1.printvalue()