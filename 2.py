class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def account_type(self):
        return "Account"

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive")
        else:
            self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            print(f"Insufficient funds for {self.owner}")
            return False
        self._balance -= amount
        return True

    def month_end(self):
        pass

    def describe(self):
        return f"{self.account_type()} | {self.owner} | Balance: {self.balance:,} VND"


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdrawals = 0

    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        if self.withdrawals >= 2:
            print(f"Withdrawal limit reached for {self.owner}")
            return False
        result = super().withdraw(amount)
        if result:
            self.withdrawals += 1
        return result

    def month_end(self):
        interest = int(self.balance * self.interest_rate)
        self.deposit(interest)
        self.withdrawals = 0
        print(f"Interest paid to {self.owner}: {interest} VND")


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def account_type(self):
        return "Checking"

    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            print(f"Overdraft limit exceeded for {self.owner}")
            return False
        self._balance -= amount
        return True

    def month_end(self):
        if self.balance < 0:
            self._balance -= 50000
            print(f"Overdraft fee charged to {self.owner}: 50,000 VND")



s = SavingsAccount("An", 1000000, 0.01)
s.withdraw(100000)
s.withdraw(100000)
s.withdraw(100000)     
s.month_end()          
print(s.describe())   

c = CheckingAccount("Binh", 200000, 500000)
c.withdraw(600000)    
c.withdraw(200000)      
c.month_end()           
print(c.describe())    