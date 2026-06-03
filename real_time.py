import json

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"ID: {self.emp_id}, Name: {self.name}, Salary: {self.salary}"

employees = {
    1: Employee(1, "Shubham", 50000),
    2: Employee(2, "Rahul", 60000),
    3: Employee(3, "Priya", 55000)
}

data = {}

for emp_id, emp in employees.items():
    data[emp_id] = {
        "name": emp.name,
        "salary": emp.salary
    }

with open("emps.json", "w") as file:
    json.dump(data, file)

with open("emps.json", "r") as file:
    loaded_data = json.load(file)

loaded_employees = {}

for emp_id, emp in loaded_data.items():
    loaded_employees[emp_id] = Employee(
        int(emp_id),
        emp["name"],
        emp["salary"]
    )

for emp in loaded_employees.values():
    print(emp)

#data analysis pipelines


import statistics

try:
    with open("sales.txt", "r") as file:
        data = [float(line.strip()) for line in file]

    mean_value = statistics.mean(data)
    median_value = statistics.median(data)

    print("Sales Statistics Summary")
    print("Total Records:", len(data))
    print("Mean:", mean_value)
    print("Median:", median_value)

except FileNotFoundError:
    print("File not found")

except ValueError:
    print("Invalid data in file")

#configuration management

import configparser

class Config:
    def __init__(self, filename):
        self.filename = filename

class DatabaseConfig(Config):
    def load_config(self):
        config = configparser.ConfigParser()
        config.read(self.filename)

        required_keys = ["host", "user", "password", "database"]

        if "DATABASE" not in config:
            print("DATABASE section not found")
            return

        for key in required_keys:
            if key not in config["DATABASE"]:
                print(key, "is missing")
                return

        print("Database Configuration")
        print("Host:", config["DATABASE"]["host"])
        print("User:", config["DATABASE"]["user"])
        print("Password:", config["DATABASE"]["password"])
        print("Database:", config["DATABASE"]["database"])

db = DatabaseConfig("db.ini")
db.load_config()

#csv data processor

import csv

employees = []

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

high_salary = [emp for emp in employees if emp["salary"] > 50000]

average_salary = sum(emp["salary"] for emp in employees) / len(employees)

print("Employees with salary > 50000:")
for emp in high_salary:
    print(emp)

print("Average Salary:", average_salary)

#expense tracker
import csv
from datetime import datetime

current_month = datetime.now().month
current_year = datetime.now().year

expenses = []

with open("expenses.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["amount"] = float(row["amount"])
        row["date"] = datetime.strptime(row["date"], "%Y-%m-%d")
        expenses.append(row)

current_expenses = [
    exp for exp in expenses
    if exp["date"].month == current_month
    and exp["date"].year == current_year
]

category_totals = {}

for exp in current_expenses:
    category = exp["category"]
    category_totals[category] = category_totals.get(category, 0) + exp["amount"]

print("Expense Summary")

for category, total in category_totals.items():
    print(category, ":", total)


#api response handler
import requests

class Weather:
    def get_weather(self):
        url = "https://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_API_KEY&units=metric"

        try:
            response = requests.get(url)

            if response.status_code == 404:
                print("City not found")
                return

            data = response.json()

            temperature = data["main"]["temp"]
            condition = data["weather"][0]["main"]

            print("Weather Report")
            print("Temperature:", temperature, "°C")
            print("Condition:", condition)

        except requests.exceptions.ConnectionError:
            print("Network Error")

        except Exception as e:
            print("Error:", e)

w = Weather()
w.get_weather()