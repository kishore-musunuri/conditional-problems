signal = input("Enter traffic signal color (Red/Yellow/Green): ")
if signal.lower() == "red":
    print("Action: Stop")
elif signal.lower() == "yellow":
    print("Action: Get Ready / Wait")
elif signal.lower() == "green":
    print("Action: Go")
else:
    print("Invalid traffic signal color")