#multiple instances

class employee:
    def __init__(self,name):
        self.name = name
    def display(self):
        print("Employee name :",self.name)
emp1 = employee("hanshika")
emp2 = employee("varthini")
emp3 = employee("sara")
emp1.display()
emp2.display()
emp3.display()

#method chaining
class Cal:
    def __init__(self, val):
        self.val = val
        self.salary = 0

    def sal(self, sal):
        if not isinstance(sal, int):
            return self
        self.salary = sal
        return self

    def apply_raise(self, am):
        if not isinstance(am, int):
            return self
        self.salary += am
        return self

    def display(self):
        print("Salary:", self.salary)
        return self

c = Cal("employee")
c.sal(50000).apply_raise(5000).display()