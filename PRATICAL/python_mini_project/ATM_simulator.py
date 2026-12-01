
balance = 5000
def show_menu():
    print("\n=====ATM======")
    print("1. check balence")
    print("2. deposit")
    print("3. withdraw")
    print("4. Exit")

def check_balance():
    print("currunt balance : ","₹",balance)

def deposit():
    global balance
    amount = float(input("enter your amount for deposit"))
    balance += amount
    print("₹", amount,"deposit sucsuccfully ")

def withdrawl():
    global balance
    amount = int(input("enter amount to withdraw"))
    if amount > balance:
        print("Insufficient Balance!")

    else:
        balance -= amount
        print("₹", amount, "withdrawl sucsucsfull")

while True:
    show_menu()

    choice = input("enter your choice : ")

    if choice == "1":
        check_balance()
        break

    elif choice == "2":
        deposit()
        break

    elif choice == "3":
        withdrawl()
        break

    elif choice == "4":
        print("thank you for using ATM")
        break
    else:
        print("invaild choice. please try again")



