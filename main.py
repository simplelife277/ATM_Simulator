#DAY-5 ATM SIMULATOR

print("=" * 50)
print("          ATM STMULATOR")
print("=" * 50)

#initial balance
balance=5000.00

while True:
    print("\n-----------  ATM MENU  ----------------")
    print("1. Check Balance")
    print("2. Cash Deposit")
    print("3. Cash Withdraw")
    print("4. Exit")
    print("-" * 28)

    choice=input("Enter your choice(1-4) : ")

    #Check Balance
    if choice == "1":
        print(f"\nYour current balance: Rs. {balance:.2f}")

    #Cash Deposit
    elif choice == "2":
        try:
            amount = float(input("Enter a Deposit Amount: "))

            if amount > 0:
                balance += amount
                print("Cash Deposit successful")
                print(f"update balance: Rs. {balance:.2f}")
            else:
                print("Invalid amount! Deposit must be greater than 0.")
        except ValueError:
            print("Invalid Input! Please enter a number.")

    #Cash Withdraw
    elif choice == "3":
        try:
            amount = float(input("Enter a Withdraw Amount: "))

            if amount<=0:
                print("Invalid amount! Withdraw must be greater than 0.")
            elif amount > balance:
                print("Insufficient balance!")
            else:
                balance -= amount
                print("Cash Withdraw successful")
                print(f"Remaining balance: Rs. {balance:.2f}")

        except ValueError:
            print("Invalid Input! please enter a number.")

    #Exit
    elif choice == "4":
        print("\nThank You for using our ATM")
        print("Have a good day!")
        break

    #Invalid choice
    else:
        print("Invalid choice! Please enter 1,2,3 or 4.")

print("=" *50)