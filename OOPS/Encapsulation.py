

class Employee:
    def __init__(self,name,prof,sal):
        self.name=name
        self.prof=prof
        self.__sal=sal      #private

    def print_sal(self):
            return self.__sal

emp1=Employee('Azeem','Data Analyst',10000)
print(emp1.name)
print(emp1.prof)
# print(emp1.__sal)
print(emp1.print_sal())

