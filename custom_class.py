#polymorphism

class employee:
    def work(self):
        return "employee is working"
class manager(employee):
    def work(self):
        return "manager is maanaging"
class developer(employee):
    def work(self):
        return "developer is developing"

m = manager()
d = developer()
print(m.work())
print(d.work())

#class method
class Emp:
    def __init__(self, name, sal):
        self.name = name
        self.sal = sal

    @classmethod
    def f(cls,data):
        name, sal = data.split(',')
        sal = int(sal)
        return cls(name, sal)

    def display(self):
        print("Employee name:", self.name)
        print("Employee salary:", self.sal)

e = Emp.f("Shubham,50000")
e.display()