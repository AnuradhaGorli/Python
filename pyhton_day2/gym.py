age=int(input('enter an age:'))
weight=int(input('enter a weight'))
height=float(input('enter a height'))
if age>18 and weight >50 and height >5.5:
    print('fitness category A')
elif age>25 and weigth >60 :
    print('fitness category B')
else:
    print('Basic category')