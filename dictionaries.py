#update dictionary

emp1 = {
    "name" : "hanshika",
    "age" : 19
}
emp2 ={
    "name" : "varthini",
    "age" : 20
}

def update_dic(emp1,emp2):
    if not isinstance(emp1,dict) or not isinstance(emp2,dict):
        return "invalid input"
    emp1.update(emp2)
    return emp1

print(update_dic(emp1,emp2))

#nested dictionary
employees = {
    "HR": {
        "Alice": 50000,
        "Bob": 55000
    },
    "IT": {
        "Charlie": 70000,
        "David": 75000
    },
    "Finance": {
        "Eva": 65000,
        "Frank": 68000
    }
}

def get_salary(department, employee):
    if department not in employees:
        return "Department not found"
    if employee not in employees[department]:
        return "Employee not found"
    return employees[department][employee]

department = input("Enter department: ")
employee = input("Enter employee name: ")

result = get_salary(department, employee)
print(result)
    
   