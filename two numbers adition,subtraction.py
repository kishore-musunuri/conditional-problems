n1=int(input('enter number:'))
n2=int(input('enter number:'))
operater=input('enter operator(+,-,*,/)')
if operater=="+":
    print("result=",n1+n2)
elif operater=="-":
    print("result=",n1-n2)
elif operater=="*":
    print("result=",n1*n2)
elif operater=="/":
    if n2!=0:
        print("result=",n1/n2)
    else:
        print('not divisible')
else:
    print('enter given operator')
