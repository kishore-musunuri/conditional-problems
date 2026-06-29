
balance = 10000
withdrawal_limit = 5000
amount = float(input("Enter amount to withdraw: "))
if amount > balance:
    print("Transaction Denied: Insufficient balance.")
elif amount > withdrawal_limit:
    print("Transaction Denied: Exceeds withdrawal limit of ₹", withdrawal_limit)
else:
    balance -= amount
    print("Transaction Successful!")
    print("Amount Withdrawn: ₹", amount)
    print("Remaining Balance: ₹", balance)