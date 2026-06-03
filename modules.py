# import standard module

from math import *

def cal(num):
    if not isinstance(num,(int, float)):
        return "invalid input"
    if(num<0):
        return "number should be a non-negative number"
    area = pi*num**2
    if isinstance(area,(int,float)):
        return f"area of circle with radius {num} is: {area:.2f}"
    return "error occurred"

ans = cal("5")
print(ans)


#all import
def math_op(num1,num2):
    if not isinstance(num1,(int,float)) or not isinstance(num2,(int,float)):
        return "invalid input"
    sq = sqrt(num1)
    p = pow(num1,num2)
    pii =pi*num1*num2
    return f"the square root of{num1} is {sq:.2f}, the power of {num1} to {num2} is {p:.2f}, and the product of pi, {num1} and {num2} is {pii:.2f}"
    
ans = math_op(4,2)
print(ans)