#student,fname,lname,age,cllg---create 5 details
class Student:
    def setvalue(self,fname,lname,age,clgname):
        self.fname=fname
        self.lname=lname
        self.age=age
        self.clgname=clgname
    def printvalue(self):
        print(self.fname,self.lname,self.age,self.clgname)
st1=Student()
st2=Student()
st3=Student()
st4=Student()
st5=Student()
st1.setvalue('Sachin','Tendulkar',45,'SCMS College')
st2.setvalue('Lionel','Messi',34,'Maharajas College')
st3.setvalue('Virat','Kohli',29,'NUALS College')
st4.setvalue('Cristiano','Ronaldo',37,'Rajagiri College')
st5.setvalue('Mohammed','Kutti',76,'Maharajas College')
st1.printvalue()
st2.printvalue()
st3.printvalue()
st4.printvalue()
st5.printvalue()