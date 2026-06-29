#Write a Python program to input temperature and print: 
temp=int(input('enter temperature:'))
if temp>=40:
    print('very hot')
elif temp<40 and temp>=30:
    print('hot')
elif temp<20 and temp>=29:
    print('warm')
else:
    print('cold')