class Bankaccount:
    def __init__(self,owner,intial_bal=0):
        self.owner=owner
        self.__balance=intial_bal
    @property
    def balance(self):
        return self.__balance
    def deposit(self,amount):
        if amount<=0:
            raise ValueError("Deposit must be positive.")
        self.__balance+=amount
    def withdraw(self,amount):
        if amount>self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -=amount

acc=Bankaccount("kanhu",1000)
print(acc.owner)


acc.deposit(6)
print(acc.balance)
acc.withdraw(59)
print(acc.balance)