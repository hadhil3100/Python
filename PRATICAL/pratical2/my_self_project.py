
print("-----welcome to sentence changer------('you can change you sentence to uperrcase or lower case and more ')")

sentence = input("enter a sentence : ")

while True:
    print("uppercase")
    print("or")
    print("lowercase")
    mi = input("Enter : ")

    if  mi == "uppercase":
        print("here :", sentence.upper())
        break

    elif mi == "lowercase":
        print("here 👉🏻 : ", sentence.lower())
        break

    else:
        print("!!! sorry we can't you type invailed code!!!!!")    

