class ABC():
    def side(self):
        pass

class shape(ABC):
    def __init__(self,sides):
        self.sides=sides
    def side(self):
        return self.sides

square=shape(4)
triangle=shape(3)
print("no of sides in square",square.side())
print("no of sides in triangle", triangle.side())