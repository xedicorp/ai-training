def add_tax(price):
    total = price + (price * 0.10)
    return total

final_bill = add_tax(200)
print("Final bill:", final_bill)
