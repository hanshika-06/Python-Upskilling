salary = 75000.5
tax_rate= 0.18

def calculate_tax(salary, tax_rate):
    if(salary<0):
        return "salary amount is invalid"
    if(tax_rate<0 or tax_rate>1):
        return "tax rate is invalid"
    
    amount = tax_rate*salary
    total_sal = salary-amount
    return total_sal

amounts = calculate_tax(salary, tax_rate)
if(isinstance(amounts,(int,float))):
    print(f"Total salary after tax is: {amounts:.2f}")
else:
    print(amounts)
