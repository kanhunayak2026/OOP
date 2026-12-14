class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def full_name(self):
        return f"{self.brand} {self.model}"
    def get_brand()
class Eletric(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size
my_tesla=Eletric("Tesla","model s","86gwkh")
print(my_tesla.model)
print(my_tesla.full_name())