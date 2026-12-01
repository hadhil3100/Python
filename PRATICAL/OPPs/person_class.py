class person:

   def __init__(self, name,age):
      self.name = name
      self.age = age

    

    #method
    def greet(self):
      print("hallo, ", self.name)



p = person("alice", 22)
p2 = person("rahul", 30)

p.greet()