# Simple SIM Service Care Console App
# I'm just writing what I know, nothing fancy.

# starting balance for user
balance = 250  # I just set random balance


def main_menu():
    print("\n===== SIM SERVICE CARE SYSTEM =====")
    print("1. Check Balance")
    print("2. Recharge Balance")
    print("3. Activate Internet Package")
    print("4. Check SIM Number")
    print("5. Exit")
    # I added 5 services, as you asked


def check_balance():
    # just prints balance
    print(f"\nYour current balance is: {balance} Rs")


def recharge():
    global balance
    # take input from user and recharge
    amount = int(input("\nEnter amount to recharge: "))
    balance += amount
    print(f"Recharge successful! New balance: {balance} Rs")


def internet_package():
    global balance

    print("\n--- Internet Packages ---")
    print("1. 1GB - 50 Rs")
    print("2. 3GB - 120 Rs")
    print("3. 10GB - 250 Rs")

    pkg = int(input("Choose package: "))

    if pkg == 1:
        cost = 50
    elif pkg == 2:
        cost = 120
    elif pkg == 3:
        cost = 250
    else:
        print("Invalid choice bro.")
        return

    # checking if balance is enough
    if balance >= cost:
        balance -= cost
        print("Package activated successfully!")
        print(f"Remaining balance: {balance} Rs")
    else:
        print("Not enough balance! Recharge first.")


def check_sim_number():
    # I just print a fake number for demo
    print("\nYour SIM number is: 0300-1234567")


# main loop
while True:
    main_menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        recharge()
    elif choice == "3":
        internet_package()
    elif choice == "4":
        check_sim_number()
    elif choice == "5":
        print("Thanks for using SIM Care System :)")
        break
    else:
        print("Please enter valid option.")