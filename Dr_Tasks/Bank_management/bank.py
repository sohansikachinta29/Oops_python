class BankAccount:

    bank_name = "State Bank of India"
    total_accounts = 0
    interest_rate = 4.0
    MIN_BALANCE = 500
    _next_account_number = 10001

    def __init__(self, holder_name, account_type, balance, pin):
        self.holder_name = holder_name
        self._account_number = BankAccount._next_account_number
        self._account_type = account_type
        self.__balance = balance
        self.__pin = pin

        BankAccount._next_account_number +=1
        BankAccount.total_accounts+=1
    
    @property
    def account_number(self):
        return self._account_number
    
    @property 
    def balance(self):
        return self.__balance
    
    
    def __str__(self):
        return (f"Account[{self._account_number}] {self.holder_name} | {self._account_type} | RS.{self.__balance}")

    def deposit(self,amount):
        if(amount<=0):
            raise ValueError ("Blocked (negative): Deposit amount must be positive")
        else:
            self.__balance += amount
            print(f"Deposit {amount} -> {self.__balance}")
        
    @classmethod
    def get_total_accounts(cls):
        return BankAccount.total_accounts
    
    def __verify_pin(self,pin):
        return pin == self.__pin
    
    def withdraw(self,amount,pin):
        if(BankAccount.__verify_pin(self,pin)):
            if(self.__balance-amount < BankAccount.MIN_BALANCE):
                raise ValueError (f"Blocked (below min): Insufficient funds. Minimum balance {BankAccount.MIN_BALANCE} must reamin")
            else:
                self.__balance -= amount
                print(f"Withdraw {amount} -> {self.__balance}")
        else:
            raise ValueError ("Blocked (wrong PIN): Incorrect PIN")
    
    def change_pin(self,old_pin,new_pin):
        if(BankAccount.__verify_pin(self,old_pin)):
            if(len(str(new_pin))==4):
                self.__pin = new_pin
                print("PIN changed successfully")
            else:
                raise ValueError ("PIN should be 4 digits")
        else:
            raise ValueError ("Incorrect PIN")
    
    def add_annual_interest(self):
        interest = self.__balance * BankAccount.interest_rate/100
        self.__balance = self.__balance + interest
        return interest
    

            
    

        

