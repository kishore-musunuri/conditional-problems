#Write a Python program to check whether a number is a multiple of 3 or 5 but not both.

n=int(input('enter number:'))
if n%3==0 :
    print('divisible by 3')
if n%5==0:
    print('divisible by 5')
if n%3==0 and n%5==0:
    print('divisible by both')