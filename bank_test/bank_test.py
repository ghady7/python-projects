import getpass

class BankAccount:
    users = {} 
    next_id = 1 
    def __init__(self, owner, password, balance=0):
        self.owner = owner
        self.password = password
        self.balance = balance
        self.user_id = BankAccount.next_id
        BankAccount.next_id += 1

        BankAccount.users[self.user_id] = self

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
            return
        self.balance += amount
        print(f"{amount} deposited. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
            return
        self.balance -= amount
        print(f"{amount} withdrawn. New balance: {self.balance}")

    def show(self):
        print(f"User_Name: {self.owner}\nBalance: {self.balance}")


def main():
    while True:
        choice = input(
            """
Enter the choice:
1) Create a new user
2) Login as a user
3) Exit
> """
        ).strip().lower()

        if choice in ("1", "create", "cr"):
            username = input("Username: ")
            while True:
                try:
                    balance = float(input("Initial Balance: "))
                    break
                except ValueError:
                    print("Please enter a valid number for balance.")
            while True:
                password = getpass.getpass("Password (4 digits): ")
                if password.isdigit() and len(password) == 4:
                    break
                print("Password must be exactly 4 digits.")
            
            user = BankAccount(username, password, balance)
            print(f"Account created successfully! Your User ID is: {user.user_id}")

        elif choice in ("2", "login", "log"):
            login = False
            user = None
            while not login:
                try:
                    login_id = int(input("Enter User ID: "))
                except ValueError:
                    print("User ID must be numeric.")
                    continue

                if login_id not in BankAccount.users:
                    print("No valid user with this ID.")
                    break

                user = BankAccount.users[login_id]

                login_pass = getpass.getpass("Enter Password (0000 to exit): ")
                if login_pass == "0000":
                    break
                elif login_pass == user.password:
                    login = True
                    print(f"Welcome, {user.owner}!")
                else:
                    print("Wrong password. Try again.")

            if login:
                while True:
                    action = input(
                        """
Choose an option:
1) Deposit
2) Withdraw
3) Show balance
4) Logout
> """
                    ).strip().lower()

                    if action in ("1", "deposit", "d"):
                        try:
                            amount = float(input("Enter amount to deposit: "))
                        except ValueError:
                            print("Invalid number.")
                            continue
                        user.deposit(amount)

                    elif action in ("2", "withdraw", "w"):
                        try:
                            amount = float(input("Enter amount to withdraw: "))
                        except ValueError:
                            print("Invalid number.")
                            continue
                        user.withdraw(amount)

                    elif action in ("3", "show", "s"):
                        user.show()

                    elif action in ("4", "exit", "logout", "e"):
                        print("Logging out...")
                        break

                    else:
                        print("Invalid choice. Try again.")

        elif choice in ("3", "exit", "e"):
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
