# Q10: ATM Simulator

balance = 10000

while True:
    print("\n1.Check Balance 2.Deposit 3.Withdraw 4.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        print("Balance:", balance)

    elif choice == '2':
        amount = float(input("Enter amount: "))
        balance += amount
        print("Deposit successful")

    elif choice == '3':
        amount = float(input("Enter amount: "))
        if balance - amount >= 500:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    elif choice == '4':
        break