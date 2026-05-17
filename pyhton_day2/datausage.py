c1_speed=int(input('enter a value1:'))
c2_datausage=int(input('enter a value2:'))
c3_remainingdays=int(input('enter a value3:'))
if c1_speed > 100 and c2_datausage > 500 and  c3_remainingdays > 20:
    print('primeum plan')
elif c1_speed>50 and c2_datausage>250 and c3_remainingdays>10:
    print('Standard plan') 
else:
    print('Basic plan ')
