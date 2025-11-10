class Account:
    def __init__(self, balance=50):
        if balance >= 50:
            self.balance = balance
        else:
            self.balance = 50
    
    def getBalance(self):
        return self.balance

    def deposit(self, amt):
        if amt > 0:
            self.balance = self.balance + amt
            return True
        return False

    def withdraw(self, amt):
        if amt < self.balance:
            self.balance = self.balance - amt
            return True
        return False


class Customer:
    def __init__(self, f, l):
        self.firstName = f
        self.lastName = l
        self.account = None
    
    def getFirstName(self):
        return self.firstName
    
    def getLastName(self):
        return self.lastName
    
    def getAccount(self):
        return self.account
    
    def setAccount(self, acct):
        self.account = acct


class Bank:
    def __init__(self, bName):
        self.bankName = bName
        self.customers = []
        self.numberOfCustomers = 0
    
    def addCustomer(self, f, l):
        new_customer = Customer(f, l)
        self.customers.append(new_customer)
        self.numberOfCustomers += 1
    
    def getNumOfCustomers(self):
            return self.numberOfCustomers
    
    def getCustomer(self, index):
        if 0 <= index < self.numberOfCustomers:
            return self.customers[index]
        return None

if __name__ == "__main__":
    print("=== Banking System Demo ===\n")
    
    # Create a bank
    myBank = Bank("Whylo Bank")
    print(f"Bank created: {myBank.bankName}")
    
    # Add customers
    myBank.addCustomer("Ilham", "Brando")
    myBank.addCustomer("Franco", "Keanu")
    myBank.addCustomer("Winston", "Davin")
    
    print(f"Total customers: {myBank.getNumOfCustomers()}\n")
    
    # Create accounts for customers
    customer1 = myBank.getCustomer(0)
    account1 = Account(100)  # Starting balance of 100
    customer1.setAccount(account1)
    
    customer2 = myBank.getCustomer(1)
    account2 = Account(200)  # Starting balance of 200
    customer2.setAccount(account2)
    
    customer3 = myBank.getCustomer(2)
    account3 = Account(30)  # Will default to 50 (minimum)
    customer3.setAccount(account3)
    
    # Display customer information
    print("=== Customer Accounts ===")
    for i in range(myBank.getNumOfCustomers()):
        customer = myBank.getCustomer(i)
        print(f"\nCustomer {i+1}: {customer.getFirstName()} {customer.getLastName()}")
        if customer.getAccount():
            print(f"  Balance: ${customer.getAccount().getBalance():.2f}")
    
    # Perform transactions
    print("\n=== Transactions ===")
    
    # Customer 1 deposits money
    print(f"\n{customer1.getFirstName()} deposits $50")
    if customer1.getAccount().deposit(50):
        print(f"  Success! New balance: ${customer1.getAccount().getBalance():.2f}")
    
    # Customer 1 withdraws money
    print(f"\n{customer1.getFirstName()} withdraws $30")
    if customer1.getAccount().withdraw(30):
        print(f"  Success! New balance: ${customer1.getAccount().getBalance():.2f}")
    
    # Customer 2 tries to withdraw too much
    print(f"\n{customer2.getFirstName()} tries to withdraw $250")
    if not customer2.getAccount().withdraw(250):
        print(f"  Failed! Insufficient funds.")
        print(f"  Current balance: ${customer2.getAccount().getBalance():.2f}")
    
    # Customer 3 deposits money
    print(f"\n{customer3.getFirstName()} deposits $100")
    if customer3.getAccount().deposit(100):
        print(f"  Success! New balance: ${customer3.getAccount().getBalance():.2f}")
    
    # Final balances
    print("\n=== Final Balances ===")
    for i in range(myBank.getNumOfCustomers()):
        customer = myBank.getCustomer(i)
        print(f"{customer.getFirstName()} {customer.getLastName()}: ${customer.getAccount().getBalance():.2f}")