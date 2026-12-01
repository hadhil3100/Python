
try:
    num = int(input("enter a number : "))
    result = 10 / num
    print(result)
        
except ValueError:
        print("enter a valid number!!!!")

except ZeroDivisionError:
        print("cannot divide by zero")
