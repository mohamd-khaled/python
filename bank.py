def show_balance(balance):
    print(f"Your Balance is {balance:.2f}")

def deposit():
    amount = float(input("Please enter the amount to be deposited: "))

    if amount <= 0 :
        print("please enter a valid amount")
        return 0
    else:
        return amount
    

def withdraw(balance):
    amount = float(input("Please enter the amount to be withdrawn: "))


    if amount > balance :
        print("not enough balance")
        return 0
    elif amount <= 0:
        print("amount must be greater than zero")
        return 0
    else:
        return amount

def main():
    balance = 0
    running = True

    while running:
        print("********************")
        print("Bank Program")
        print("********************")
        print("1-show_balance")
        print("2-deposit")
        print("3-withdraw")
        print("4-exit")
        print("********************")
        choice = input("please enter your choice(1-4): ")
        print("********************")
        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            running = False
        else:
            print("please enter valid number")
        
    print("thank you")

if(__name__) == '__main__':  
    main()