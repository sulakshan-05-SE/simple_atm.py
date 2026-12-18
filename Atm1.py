# terminal_atm.py

def atm_simulator():
    PIN = "1234"  # Default PIN
    balance = 50000  # Starting balance in LKR
    
    print("===== Welcome to Simple ATM Simulator =====")
    
    attempts = 0
    while attempts < 3:
        entered_pin = input("Please enter your 4-digit PIN: ")
        if entered_pin == PIN:
            print("\nPIN accepted. Access granted.")
            break
        else:
            print("Incorrect PIN. Try again.")
            attempts += 1
    else:
        print("\nToo many incorrect attempts. Card blocked!")
        return
    
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Funds")
        print("3. Withdraw Funds")
        print("4. Change PIN")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            print(f"Your current balance is: LKR {balance}")
        
        elif choice == "2":
            amount = float(input("Enter amount to deposit (LKR): "))
            if amount > 0:
                balance += amount
                print(f"Deposited LKR {amount}. New balance: LKR {balance}")
            else:
                print("Invalid amount. Must be greater than 0.")
        
        elif choice == "3":
            amount = float(input("Enter amount to withdraw (LKR): "))
            if 0 < amount <= balance:
                balance -= amount
                print(f"Withdrew LKR {amount}. New balance: LKR {balance}")
            else:
                print("Invalid amount or insufficient balance.")
        
        elif choice == "4":
            new_pin = input("Enter new 4-digit PIN: ")
            if len(new_pin) == 4 and new_pin.isdigit():
                PIN = new_pin
                print("PIN changed successfully!")
            else:
                print("PIN must be exactly 4 digits.")
        
        elif choice == "5":
            print("Thank you for using our ATM. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    atm_simulator()
