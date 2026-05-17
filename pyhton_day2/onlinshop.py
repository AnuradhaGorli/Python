product=int(input('enter a value1:'))
c_availability=input('enter a value2:')
p_memmbership=input('enter a value3:')
if product>1000 and c_availability=='yes' and p_memmbership=='yes':
    print('max discount')
elif product>500 and c_availability=='yes'and p_memmbership=='yes':
    print('medium')
else:
    print('no discount')