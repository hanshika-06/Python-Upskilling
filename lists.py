#create list
cart=[100,250,75]
def shopping_cart(cart):
    if not isinstance(cart,list):
        return "invalid input"
    for i in cart:
        if not isinstance(i,(int,float)):
            return "cart contains invalid items"
    print("Shoping cart Items:")
    return cart

print(shopping_cart(cart))

#append to list

carts = [100,200]
def c(carts):
    if not isinstance(carts,list):
        return "invalid input"
    for i in carts:
        if not isinstance(i,(int,float)):
            return "cart contains invalid items"
    carts.append(300)
    carts.append(400)
    print("updated the cart")
    return carts
print(c(carts))

