class CreateAccount: 
    def __init__(self,AC_NO,name,address,balance,pin):
        self.account_No = AC_NO
        self.name = name
        self.address = address
        self.balance = balance
        self.pin = pin
    def show_saving_account(self):
            print(f"AC/NO. = {self.account_No}")
            print(f"account name = {self.name}")
            print(f"address = {self.address}")           
class CheckBalance(CreateAccount):
    def __init__(self):
        pass
    def show_balance(self,pas,caf):
       # print("enter your pin to check balance.")
        if caf.pin == pas:
           print(f"Your account balance is: {caf.balance}")
        else:
            print("wrong pin.")
class WithdralMoney(CreateAccount):
    def __init__(self):
        pass
    
    def withdraw_money(self,withdra):
        self.withdra = withdra
        acbal -= withdra


    
accounts = {}
while True:
    print("\n--- bank managment system ---")
    print("1.Creat Account.")
    print("2.Check Balance")
    print("3.Withdra money.")
    print("4.Deposite money.")
    print("5.Show info.")
    print("6.Exit")


    choice = int(input("enter your choice:"))

    if choice == 1:
        acno = int(input("enter ac/no.: "))
        if acno in accounts:
            print("Account already exists!")
            continue
        acname = input("Enter name: ")
        acaddr = input("Enter address: ")
        acbal = float(input("Enter initial deposit: "))
        acpin = int(input("Set a 4-digit PIN: ")) 
        ac = CreateAccount(acno,acname,acaddr,acbal,acpin)
        accounts[acno] = ac
        print("account created successfully !")
    elif choice == 2:
        acno = int(input("enter your account number:"))
        if acno in accounts:
            pas = int(input("Enter 4-digit PIN: "))
            check = CheckBalance()
            check.show_balance(pas,caf=accounts[acno])
        else:
            print("Account not found!")
    elif choice == 3:
        acno = int(input("enter account number: "))
        if acno in accounts:
            pas = int(input("enter your pin: "))
            withdra = int(input("enter money:"))
            

    elif choice == 5:
       acno = int(input("enter your account number:"))
       if acno in accounts:
           accounts[acno].show_saving_account()
       else:
           print("wrong account number.")
    
    elif choice == 6:
        print("\n Thank you for using our bank system.")
        break
