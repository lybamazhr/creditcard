class CreditCard:

    def __init__(self, customer, bank, acccount, limit):
        self.customer = customer
        self.bank = bank
        self.account = acccount
        self.limit = limit
        self.balance = 0

    def get_customer(self):
        return self.customer

    def get_bank(self):
        return self.bank
    
    def get_account(self):
        return self.account

    def get_limit(self):
        return self.limit

    def get_balance(self):
        return self.balance
    
    def set_customer(self, customer):
        self.customer = customer
        return self.customer
        

    def charge(self, price):
        if price + self. balance > self. limit: 
            return False 
        else:
            self. balance += price
            return True