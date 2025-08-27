class Dog:
    def sound(self):
        print("Bark")
class Cat:
    def sound(self):
        print("meow")

def animal(an):
    an.sound()

animal(Dog())
animal(Cat())


