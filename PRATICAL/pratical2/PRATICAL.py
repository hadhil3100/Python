print("---welcome to Hospital Appointment---")

docters = ["dr.kareem", "dr.shujeesh", "dr.abdurahman", "dr.sakkeer", "dr.sujith"]
fees = (150,130,180,200,190)

print("docters name : ")


for i in range(len(docters)):
    print(docters[i] ("-") fees[i])



def appointment_details():
    docter_name = input("enter the docter name : ")

    if docter_name in docters:

        index = docters.index(docter_name)

        patient_name = input("enter patient's name : ")

        print("---appoiment details---")
        print("patiant name : ", patient_name )
        print("docter name : ", docter_name )
        print("fee : ",index )

    else:
        print("sorry there no docter named that ")


appointment_details()





