def get_marks():
    english = int(input("enter your english mark : "))
    maths = int(input("enter you maths mark : "))
    social =  int(input("enter your social mark : "))
    computer = int(input("enter your computer mark : "))

    return english,maths,social,computer

def calculate_total():
    english, maths, social, computer = get_marks()
 
    total =  english + maths +  social + computer
   
    
    return total
def calculate_average(total):
    average = total / 5

    return average
def find_grade(average):
    if average >= 90:
        grade = "A+"

    elif average >= 80:
        grade = "A"

    elif average >= 70:
        grade = "B"

    elif average >= 60:
        grade = "C"

    elif average >= 50:
        grade = "D"

    if average >= 50:
        result = "PASS"

    else:
        result = "FAIL"

    return result
def display_result():

    total = calculate_total()
    average = calculate_average(total)
    grade = find_grade(average)

    print("\n------RESULT--------")
    print("total mark : ",total )
    print("averege : ", average)
    print("grade: ", grade)

    
display_result()