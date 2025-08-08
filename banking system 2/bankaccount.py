class bankaccount:
    def signup_form(self,fname,lastname,pin):
        self.fname=fname
        self.lastname=lastname
        self.pin=pin
        print("Your Username is: ",fname, lastname)
        print("Your pin is: ",pin)


    def account_tittle_name(self,accountholdername):
        self.accountholdername=accountholdername
        print(self.accountholdername)


    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"your deposite amount is:{amount} and your new balance is{self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount,pin):
        if self.pin!=pin:
            print("Invalid Pin Try again")
            return 
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print(f"you have to withdraw is :{amount}")
            else:
                print("Insufficient funds.")
        else:
            print("Invalid withdrawal amount.")

    def display_balance(self):
        print(f"Your Total balance is:{self.balance}")



account = bankaccount(1000)
fname=str(input("Ente your first name: "))
lastname=str(input("Ente your last name: "))
pin=int(input("Ente your 4 digit pin: "))

account.signup_form(fname ,lastname,pin)


account.account_tittle_name("Atif") # enter account title
a= int(input("Eter your deposite amount")) 
account.deposit(a)
b=int(input("Enter your withdraw amount"))
c=int(input("Enter Your account pin only 4 Digits:  "))
account.withdraw(b,c)

account.display_balance()