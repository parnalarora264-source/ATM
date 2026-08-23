print("----------- Welcome To ATM Machine -----------")


try:
    with open("balance.txt", "r") as file:
        t = int(file.read())
except FileNotFoundError:
    t = 0



def deposite():
    global t

    y = int(input("Enter amount you want to deposit: "))

    if y > 0:
        t = t + y

        with open("balance.txt", "w") as file:
            file.write(str(t))

        print("Amount successfully deposited.")
        print("Your current balance is:", t)

    else:
        print("Invalid amount")



def widrawl():
    global t

    y = int(input("Enter amount you want to withdraw: "))

    if y <= 0:
        print("Invalid amount")

    elif y > t:
        print("Insufficient balance")

    else:
        t = t - y

        with open("balance.txt", "w") as file:
            file.write(str(t))

        print("Please collect your cash.")
        print("Your current balance is:", t)



def check():
    print("Your current balance is:", t)



inputt = int(input("Enter Your Pin: "))

if inputt == 1234:

    print("You logged in successfully!")

    while True:

        print("\n----------- ATM MENU -----------")
        print("1. Cash Withdrawal")
        print("2. Check Balance")
        print("3. Cash Deposit")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            widrawl()

        elif choice == 2:
            check()

        elif choice == 3:
            deposite()

        elif choice == 4:
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid choice. Please try again.")

else:
    print("Invalid PIN")