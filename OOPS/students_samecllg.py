#student details from same collage---fname,lname,age,clgname
class Stud:
    clg='Rajagiri College'
    def setvalue(self,fname,lname,age):
        self.fname=fname
        self.lname=lname
        self.age=age
    def printvalue(self):
        print(self.fname,self.lname,self.age,Stud.clg)

st1=Stud()
st2=Stud()
st3=Stud()

st1.setvalue('Sharukh','Khan',55)
st2.setvalue('Aamir','Khan',50)
st3.setvalue('Tovino','Thomas',25)

st1.printvalue()
st2.printvalue()
st3.printvalue()