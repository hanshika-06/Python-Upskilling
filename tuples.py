#create tuple

cooor = (10,20,30)
def dis(coor):
    if len(coor)!= 2:
        return "invalid input"
    x,y = coor
    if not isinstance(x,int) or not isinstance(y,int):
        return "invalid input"
    return x, y
print(dis(cooor))

#set intersection

set1 = {1,2,3,4,5}
set2 = {3,4,5,6,7}

def f(set1,set2):
    if not isinstance(set1,set) or not isinstance(set2,set):
        return "invalid input"
    return set1.intersection(set2)
print(f(set1,set2))