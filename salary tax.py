salary=int(input("enter salary:"))
if salary<=250000:
    print('no tax')
elif salary<=500000:
    t=salary-250000
    tax=t*5/100
    print(f'{salary}tax= ',tax)
elif salary<=100000:
    t=salary-250000
    tax=t*7/100
    print(f'{salary}tax= ',tax)

    