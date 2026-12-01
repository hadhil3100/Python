import utility
from my_package import calculator, greeter


print(utility.greet("hadhil"))
print(utility.add(10,20))

print(my_package.greeter.say_hallo("rahul"))
print()

added = my_package.calculator.add(100,200)
print(added)