# basic-try-except
def divide(a,b):
    try:
        res = a/b
        print(f"the result is {res}")
    except ZeroDivisionError:
        print("division by zero is not allowed")

divide(10,5)
divide(2,0)