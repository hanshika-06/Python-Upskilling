#basic input
name = input()

def fun(name):
    if(isinstance(name,str)):
        if(name.strip()!=""):
            return f"Hello {name}"
    return "invalid input, and name should be a string"
    
message = fun(name)
print(message)

#numeric input

def get_age():
    age = input()
    age_c = int(age)

    if(age_c) <0:
        return "age should be greater than zero"
    return f"your age is {age_c} and you next year you'll be {age_c+1}"

ans = get_age()
print(ans)

#float input

def fl():
    val = float(input())
    if(val<0):
        return "enter a positive number"
    return f"the weight {val} in pounds {val*2.20462}"
 
ans = fl()
print(ans)


