def get_bill(price, quantity):       # takes the price and how many items
    total = price * quantity         # works out the total
    discount = total * 10 / 100      # NEW: 10% of the total
    return total - discount          # NEW: sends back the reduced total

print("Bill:", get_bill(500, 2))     # prints: Bill: 900.0