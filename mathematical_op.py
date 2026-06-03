# Modulo Operator
num = 17
def fun(num):
    if(num%2==0):
        return "even"
    return "odd"

ans = fun(num)
print(f"{num} is an {ans} number")

#floor divisiom
total_bill = 0
people= 4
def split(total_bill,people):
    if(people<=0):
       return "number of people should be greater than zero"
    if(total_bill<=0):
        return "total bill amount should be greater than zero"
    amount = total_bill//people
    return amount

ams = split(total_bill,people)
if(isinstance(ams,str)):
    print(split(total_bill,people))
else:
    print(f"Each person should pay: {ams:.2f}")

#Min/Max functions

number = [50000,75000,62000,95000]
def find_min(number):
    if(len(number)==0):
        return "list is empty"
    min_value = min(number)
    return min_value

def find_max(number):
    if(len(number)==0):
        return "list is empty"
    max_value = max(number)
    return max_value

value1 = find_min(number)
value2 = find_max(number)

print(f"The minimum value is: {value1}")
print(f"The maximum value is: {value2}")

    


