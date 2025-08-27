class Parent:
    def sing(self):
        print("i can sing")
    def paint(self):
        print("i can paint")

class child(Parent):
    def dance(self):
        print("i can dance")

ch=child()
ch.sing()
ch.dance()

