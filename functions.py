#parameters

def fu(a,b):
    if not isinstance(a,(int,float)) or not isinstance(b,(int,float)):
        return "invalid input number"
    return a+b
print(fu(5,10))

#multiple parameters
def mul(a,b):
    if not isinstance(a,(int,float)) or not isinstance(b,(int,float)):
        return "invalid input number"
    if(a<0 or b<0):
        return "number should be greater than zero"
    return a*b
print(mul(5,3))
