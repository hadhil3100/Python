class person:
    def __init__(self,name):
        self.name = name

    def walk(self):
        print(self.name, "is walking")



class student(person):
    def study(self):
        print(self.name, "is stuying")



s = student("alice")
s.study()
s.walk()