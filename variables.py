def coords(cords):
    if(len(cords)!=2):
        return "invalid input"
    
    x,y = cords
    
    if(isinstance(x,(int,float)) and isinstance(y,(int,float))):
        return f"coordinates x:{x} and y:{y}"
    else:
        return "invlaid input"
    
ans = coords((10,20))
print(ans)