class BankAccount:
    def __init__(self, owner, balance=0):
        self.transactions = []
        self.owner = owner
        self._balance = balance

    def __str__(self):
        return f"Bu menim bank hesabimdir. "  # Bura özün istədiyin səliqəli formatı yaz

    @property
    def owner(self):
        return self._owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str):
            raise TypeError("The owner should be a name ")
        if not value.strip():
            raise ValueError("The owner can't be empty ")
        self._owner = value.strip().title()

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self.transactions.append(f'+{amount} AZN')
        if not isinstance(amount, (int, float)):
            raise TypeError("The amount must be integer or float ")
        if amount <= 0:
            raise ValueError("The amount must be positive ")
        self._balance += amount

    def withdraw(self, amount):
        self.transactions.append(f'-{amount} AZN')
        if amount <= 0:
            raise ValueError("This is already minus ")

        if not isinstance(amount, (int, float)):
            raise TypeError("The amount must be an integer or float ")
        if amount > self._balance:
            raise ValueError("There is no enough amount on the card ")
        else:
            self._balance -= amount
My_Account = BankAccount("Huseyn", 250)
print(My_Account.balance)
print(My_Account.withdraw)
while True:
    print(""" 
    1Check the balance
    2) increase the balance
    3)withdraw
    4)check the history
    5) Exit
""")
    option = input("Choose an operation (1- 5)")
    if option == "1":
        print("Your balance", My_Account.balance)
    elif option == "2":
        amount = float(input("Please enter the amount that you want "))
        
        print(f'you added{amount} AZN')
        print(f'Your total balance is {My_Account.balance}')

        My_Account.deposit(amount)
    elif option == "3":
        amount = float(input("Please Enter the amount that you want "))
        print(f'ypu withdrawed {amount} AZN ')
        print(f'Your total balance is {My_Account.balance}')
        My_Account.withdraw(amount)
    elif option == "4":
        print("History is checked",)
    elif option == "5":
        print("Exited")
        break
    else:
        print("There is no such an option ")

                       

My_Account = BankAccount("Huseyn", 200)

My_Account.deposit(12)  # pul artirmaq ucun
My_Account.withdraw(211)  # pul cixartmaq ucun

print(My_Account.owner)
print(My_Account.balance)
print(My_Account)
