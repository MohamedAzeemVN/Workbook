# employee details, id fname,lname,age,prof,company name where prof and company name is same
class Employee:
    prof='Python_Devops'
    Comp_name='Wipro'
    def setvalue(self,fname,lname,age):
        self.fname=fname
        self.lname=lname
        self.age=age
    def pvalue(self):
        print(self.fname,self.lname,self.age,Employee.prof,Employee.Comp_name)
emp1=Employee()
emp2=Employee()
emp3=Employee()
emp4=Employee()
emp5=Employee()
emp1.setvalue('Rohit','Sharma',36)
emp2.setvalue('Sanju','Samson',30)
emp3.setvalue('Shreyas','Iyer',29)
emp4.setvalue('Shubman','Gill',25)
emp5.setvalue('Jasprit','Bumrah',33)
emp1.pvalue()
emp2.pvalue()
emp3.pvalue()
emp4.pvalue()
emp5.pvalue()