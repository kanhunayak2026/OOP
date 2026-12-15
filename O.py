"""O — Open/Closed Principle (OCP)
The Rule: Classes should be open for extension, but closed for modification.

In plain English: when you need to add a new feature, you should add new code (a new class), not edit existing working code. Every time you edit old, tested code, you risk breaking something that already worked.

This is where Abstraction (ABC) becomes your best friend."""
from abc import ABC,abstractmethod
class Discount(ABC):
    @abstractmethod
    def apply(self,price):
        pass
class RegularDiscount(Discount):
    def apply(self,price):
        return price*0.95
class VIPDiscount(Discount):
    def apply(self,price):
        return price *0.80
class Discountcal:
    def calculate(self,discount:Discount,price):
        return discount.apply(price)
calc = Discountcal()
print(calc.calculate(RegularDiscount(), 1000))  # 950.0
print(calc.calculate(VIPDiscount(), 1000))