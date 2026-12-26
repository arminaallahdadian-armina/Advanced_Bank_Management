class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.active_is = True
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.active_is:
            raise ValueError("Account is blocked.")

        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = value

    def deposit(self, amount):
        if not self.active_is:
            raise ValueError("Account is blocked.")

        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if not self.active_is:
            raise ValueError("Account is blocked.")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient balance.")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account: {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def account_close(self):
        self.active_is = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.active_is and self.balance != 0


def main():

    account = BankAccount("Ali", 5000)

    print(account)

    account.deposit(2000)
    account.withdraw(1000)

    print("Transaction History:", account.history)
    print("Number of Transactions:", len(account))

    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    acc2 = BankAccount("Reza", 3000)

    print("Accounts Equal:", account == acc2)
    print("Account Greater:", account > acc2)

    acc3 = account + acc2
    print("Combined Account:", acc3)

    account.account_close()

    try:
        account.deposit(1000)
    except ValueError as error:
        print("Error:", error)

    print("Float Balance:", float(account))

    if account:
        print("Account is active and has balance.")
    else:
        print("Account is inactive or has no balance.")

    print("\n--- Additional Tests ---")

    test_account = BankAccount("Sara", 10000)

    # Test successful deposit
    test_account.deposit(2000)
    print("After Deposit:", test_account)

    # Test successful withdrawal
    test_account.withdraw(1000)
    print("After Withdrawal:", test_account)

    # Test invalid deposit
    try:
        test_account.deposit(0)
    except ValueError as error:
        print("Invalid Deposit Test:", error)

    # Test invalid withdrawal
    try:
        test_account.withdraw(-500)
    except ValueError as error:
        print("Invalid Withdrawal Test:", error)

    # Test insufficient balance
    try:
        test_account.withdraw(50000)
    except ValueError as error:
        print("Insufficient Balance Test:", error)

    # Test transaction history
    print("History:", test_account.history)
    print("First Transaction:", test_account[0])
    print("Second Transaction:", test_account[1])
    print("Transaction Count:", len(test_account))

    # Test repr
    print("Object Representation:", repr(test_account))

    # Test iadd
    test_account += 3000
    print("After += 3000:", test_account)

    # Test zero balance
    empty_account = BankAccount("Reza", 0)
    print("Empty Account:", empty_account)
    print("Empty Account Status:", bool(empty_account))


if __name__ == "__main__":
    main()
