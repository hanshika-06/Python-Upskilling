#complete calculator program 

def calculate(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid Operator"

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operator (+, -, *, /): ")

    result = calculate(a, b, op)

    print(f"Result: {a} {op} {b} = {result}")

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid number entered")

#shopping cart system

import math

class CartItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, name):
        self.items = [item for item in self.items if item.name != name]

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.price * item.quantity
        return total

    def print_receipt(self):
        total = self.calculate_total()
        gst = total * 0.18
        final_amount = total + gst

        print("Receipt")
        for item in self.items:
            print(item.name, "-", item.quantity, "x", item.price)

        print("Total:", total)
        print("GST (18%):", gst)
        print("Final Amount:", final_amount)

cart = ShoppingCart()

cart.add_item(CartItem("Laptop", 50000, 1))
cart.add_item(CartItem("Mouse", 500, 2))
cart.add_item(CartItem("Keyboard", 1000, 1))

cart.remove_item("Mouse")

cart.print_receipt()

#temperature gui

from tabulate import tabulate

class Converter:
    def c_to_f(self, c):
        return (c * 9/5) + 32

    def f_to_c(self, f):
        return (f - 32) * 5/9

    def c_to_k(self, c):
        return c + 273.15

    def k_to_c(self, k):
        return k - 273.15

converter = Converter()

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
print("3. Celsius to Kelvin")
print("4. Kelvin to Celsius")

choice = int(input("Enter your choice: "))
temp = float(input("Enter temperature: "))

if choice == 1:
    result = converter.c_to_f(temp)
    data = [["Celsius", f"{temp:.2f}"], ["Fahrenheit", f"{result:.2f}"]]

elif choice == 2:
    result = converter.f_to_c(temp)
    data = [["Fahrenheit", f"{temp:.2f}"], ["Celsius", f"{result:.2f}"]]

elif choice == 3:
    result = converter.c_to_k(temp)
    data = [["Celsius", f"{temp:.2f}"], ["Kelvin", f"{result:.2f}"]]

elif choice == 4:
    result = converter.k_to_c(temp)
    data = [["Kelvin", f"{temp:.2f}"], ["Celsius", f"{result:.2f}"]]

else:
    print("Invalid Choice")
    exit()

print(tabulate(data, headers=["Unit", "Value"], tablefmt="grid"))

#backup utility
import os
import shutil

source_folder = "source"
backup_folder = "backup"

copied_files = set()

try:
    os.makedirs(backup_folder, exist_ok=True)

    for file in os.listdir(source_folder):
        source_path = os.path.join(source_folder, file)
        backup_path = os.path.join(backup_folder, file)

        if file in copied_files or os.path.exists(backup_path):
            with open("backup.log", "a") as log:
                log.write(f"Skipped duplicate: {file}\n")
            continue

        shutil.copy2(source_path, backup_path)
        copied_files.add(file)

        with open("backup.log", "a") as log:
            log.write(f"Copied: {file}\n")

    print("Backup completed")

except FileNotFoundError:
    print("Source folder not found")

except PermissionError:
    print("Permission denied")


#url shortener
import hashlib

class URLShortener:
    def __init__(self):
        self.urls = {}

    def shorten_url(self, url):
        short_url = hashlib.md5(url.encode()).hexdigest()[:6]
        self.urls[short_url] = url
        return short_url

    def get_url(self, short_url):
        return self.urls.get(short_url, "URL not found")

shortener = URLShortener()

url = "https://www.google.com"

short_code = shortener.shorten_url(url)

print("Original URL:", url)
print("Short URL:", short_code)

print("Retrieved URL:", shortener.get_url(short_code))

#gradebook system

import json

students = {}

def add_grade(name, grade):
    if grade < 0 or grade > 100:
        print("Invalid Grade")
        return

    if name not in students:
        students[name] = []

    students[name].append(grade)

def calculate_gpa(name):
    if name in students:
        return sum(students[name]) / len(students[name])
    return 0

def save_data():
    with open("grades.json", "w") as file:
        json.dump(students, file)

def load_data():
    global students
    with open("grades.json", "r") as file:
        students = json.load(file)

add_grade("Shubham", 85)
add_grade("Shubham", 90)
add_grade("Rahul", 75)
add_grade("Rahul", 80)

save_data()
load_data()

for name in students:
    print(name, "GPA:", calculate_gpa(name))

class_average = sum(
    calculate_gpa(name) for name in students
) / len(students)

print("Class Average:", class_average)

#task schedular

from datetime import datetime

class Task:
    def __init__(self, name, due_date, priority):
        self.name = name
        self.due_date = datetime.strptime(due_date, "%Y-%m-%d")
        self.priority = priority

tasks = [
    Task("Project", "2026-09-10", "High"),
    Task("Assignment", "2026-08-15", "Medium"),
    Task("Exam Prep", "2026-07-20", "High")
]

tasks.sort(key=lambda task: task.due_date)

today = datetime.now()

overdue_tasks = [task for task in tasks if task.due_date < today]

print("Task Schedule")

for task in tasks:
    print(
        task.name,
        "| Due Date:", task.due_date.strftime("%Y-%m-%d"),
        "| Priority:", task.priority
    )

print("\nOverdue Tasks")

for task in overdue_tasks:
    print(task.name)

#inventory manager
class Product:
    def __init__(self, name):
        self.name = name

class Perishable(Product):
    pass

class Electronics(Product):
    pass

inventory = {
    "Milk": 5,
    "Bread": 20,
    "Laptop": 3,
    "Mobile": 15
}

products = [
    Perishable("Milk"),
    Perishable("Bread"),
    Electronics("Laptop"),
    Electronics("Mobile")
]

low_stock = {name for name, stock in inventory.items() if stock < 10}

print("Inventory Summary")

for product in products:
    print(product.name, "- Stock:", inventory[product.name])

print("\nLow Stock Alerts")

for item in low_stock:
    print(item)


#budget planner
import matplotlib.pyplot as plt

class Category:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.spent = 0

categories = {
    "Food": Category("Food", 5000),
    "Travel": Category("Travel", 3000),
    "Shopping": Category("Shopping", 4000)
}

while True:
    category = input("Enter category (Food/Travel/Shopping) or 'exit': ").title()

    if category.lower() == "exit":
        break

    if category not in categories:
        print("Invalid Category")
        continue

    amount = float(input("Enter expense amount: "))

    categories[category].spent += amount

    if categories[category].spent > categories[category].limit:
        print("Alert! Budget exceeded for", category)

labels = []
amounts = []

print("\nBudget Summary")

for category in categories.values():
    print(
        category.name,
        "- Spent:", category.spent,
        "/ Limit:", category.limit
    )

    labels.append(category.name)
    amounts.append(category.spent)

if sum(amounts) == 0:
    print("No expenses entered")
else:
    plt.pie(amounts, labels=labels, autopct="%1.1f%%")
    plt.title("Monthly Budget Distribution")
    plt.show()