
amount = float(input("Enter shopping amount: ₹"))
if amount > 5000:
    discount = 20
elif amount > 2000:
    discount = 10
else:
    discount = 0
discount_amount = amount * discount / 100
final_amount = amount - discount_amount
print("Shopping Amount: ₹", amount)
print("Discount Applied:", discount, "%")
print("Discount Amount: ₹", discount_amount)
print("Final Amount to Pay: ₹", final_amount)