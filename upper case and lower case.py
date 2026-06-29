c=input('enter letter:')
if c.isupper():
    print("upper case letter")
elif c.islower():
    print("lower case letter")
elif c.isdigit():
    print(" digit")
else:
    print('special charector')