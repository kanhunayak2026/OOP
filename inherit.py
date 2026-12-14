class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def work(self):
        return f"{self.name} is working"
    def anual_bonus(self):
        return self.salary*0.05
class Developer(Employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language=language

    def work(self):
        return f"{self.name} is working with{self.language} code"
    def annual_bonus(self):
        return self.salary *0.06
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def work(self):
        return f"{self.name} is managing a team of {self.team_size}."

    def annual_bonus(self):
        return self.salary * 0.15

dev=Developer("alice",100000,"python")
mgr=Manager("bob",4000000,8)
print(dev.work())
print(mgr.work())
print(dev.annual_bonus())

