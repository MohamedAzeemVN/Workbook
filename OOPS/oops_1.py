class Human:                        #always start with capital letters while naming class.
    def speak(self):                #self is a instant keyword
        print("i can speak")
    def walk(self):
        print("i can walk")
    def eat(self):
        print("i can eat")
    def run(self):                  # in oops functions inside class are called method, it is used to define
        print("i can run")          # properties/features of class

azeem=Human()                       # syntax for creating obj == varname=classname()
azeem.eat()
azeem.run()

milu=Human()                        # we can create as many object as we like.
milu.speak()
milu.walk()                         # reference syntax====obj_name.methodname()


