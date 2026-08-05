from bank import *

def main():
    print("Bank: ", BankAccount.bank_name)
    b1=BankAccount("Ravi kumar","Savings", 5000.00,1011)
    b2 = BankAccount("Anita Sharma","Current",20000.0,1022)
    print(b1)
    print(b2)
    print("Total accounts: ",BankAccount.get_total_accounts())
    b1.deposit(2000)
    try:
        b1.withdraw(1500,1011)
    except ValueError as e:
        print(e)
    print("Interest added: ",b1.add_annual_interest())
    print("Balance now: ", b1.balance)
    try:
        b1.change_pin(1011,1234)
    except ValueError as e:
        print(e)
    
    try:
        b1.withdraw(1500,101)
    except ValueError as e:
        print(e)
    
    try:
        b2.withdraw(90000000,1022)
    except ValueError as e:
        print(e)
    
    try:
        b1.deposit(-9)
    except ValueError as e:
        print(e)

    try:
        b1.balance=9999999999999999
    except AttributeError as e:
        print("Blocked (write balance): ",e)

if __name__=="__main__":
    main()