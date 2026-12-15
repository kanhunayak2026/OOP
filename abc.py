from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
    def name(self):
        print("i wish i would be there")
class Square(Shape):
    def __init__(self,side):

        self.side=side
    def area(self):
        return self.side*self.side
    def perimeter(self):
        return 4*self.side
sq=Square(5)
print(sq.area())
print(sq.name())

