try:
    num = int(input("enter a number"))
    result = 10 / num
    print(result)
except ValueError:
    print("enter a vaild number")
except ZeroDivisionError:
    print("cannot divide by zero")

else:
    print("calculation sucsuccfull")

finally:
    print("pogram ended.. Thank you....")