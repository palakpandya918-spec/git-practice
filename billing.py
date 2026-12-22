def get_bill(price, quantity):      
    total = price * quantity         
    discount = total * 10 / 100      
    return total - discount          

print("Bill:", get_bill(500, 2))     