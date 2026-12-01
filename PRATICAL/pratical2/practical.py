# print("---------welcome to movie ticket booking---------------")

# movies = ["jailer_2", "vayzha_2","bahubali", "his_tory", "leo"]
# prices = ("250","199","150","199","100")

# print("avaible movies:")

# for i in range(len(movies)):
#     print(movies[i], "-", prices[i])

# movie_name = input("enter the movie name : ")

# if movie_name in movies:
#     index = movies.index(movie_name)

#     tickets_number = int(input("number of ticket"))

#     total_cost = prices[index]  * tickets_number

#     print("movie name : ", movie_name.upper)
#     print("price : ", prices[index])
#     print("number of tickets : ",tickets_number)
#     print("total cost : ",total_cost)

# else:
#     print("sorry we don't have that m")



#Requirements Create a private attribute __marks. 
#Initialize the student's name and marks using a constructor. 
#Create a get_marks() method to display the marks. 
#Create a set_marks() method to update the marks. Allow marks only between 0 and 100.

class student:
    def __init__(self,name,marks):
       self.name = name
       self.__marks = marks

    def get_marks(self):
        print("marks: ", self.__marks)

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("updated")


student1 = student("Hadhil", 89)

student1.get_marks()

student1.set_marks(95)

student1.get_marks()

student1.set_marks(150)


print(student1.__marks)