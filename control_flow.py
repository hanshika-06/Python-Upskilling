#simple if

marks = 88
def check(marks):
    if not isinstance(marks,(int,float)):
        return "invalid input"
    if(marks<0 or marks>100):
        return "marks should be between 0 and 100"
    
    if(marks>=45):
        return "pass"
    return "fail"

print(check(marks))

#if-else

num = 98
def check(num):

    if not isinstance(num,(int,float)):
        return "invalid input"

    if(num%2==0):
        return "even"
    else:
        return "odd"
print(check(num))

#if-elif-else

score = 45

def grade(score):
    if not isinstance(score,(int,float)):
        return "invalid input"
    
    if(score<0 or score>100):
        return "score should be between 0 and 100"

    if(score>=90):
        return "A"
    elif(score>=80 and score<90):
        return "B"
    else:
        return "C"

print(f"Grade: {grade(score)}")

#nested if

user = "admin"
pwd ="pass123"

def login(user,pwd):
    if not isinstance(user,str) or  not isinstance(pwd,str):
        return "invalid input"
    if(user=="admin"):
        if(pwd=="pass123"):
            return "login successful"
        else:
            return "invalid password"
    else:
        return "invalid username"

print(login(user,pwd))


#for loop basics

count = 5

def fun(count):
    if not isinstance(count,int):
        return "invalid input"
    if(count<0):
        return "count should be greater than 0"
    for i in range(1, count+1):
        print(i)

fun(count)

#while loop basics
a=5
def c(a):
    if(a<0):
        return "number should be greater than 0"
    if not isinstance(a,int):
        return "invalid input"
    else:
        while(a>0):
            print(a)
            a=a-1
c(a)

#break statement
a=45
b=100
def checking():
    if(a>b):
        print("a should be less than b")
    for i in range(a,b):
        if(i%2==0):
            print(i)
            break
checking()

#continue statement
r = 10
def skips(r):
    if not isinstance(r,int):
        return "invalid input"
    if(r<=0):
        return "number should be greater than 0"
    t=0
    for i in range(r):
        if(i%2==0):
            continue
        else:
            t = t+i
    return t

ans = skips(r)
print(f"The sum of odd numbers between {ans}")

#pass statement

a = 3
def t(a):
    if not isinstance(a,int):
        return "invalid input"
    if(a<0):
        return "number should be greater than 0"
    for i in range(1,10):
        if(i==a):
            pass
        else:
            print(i)

t(a)

