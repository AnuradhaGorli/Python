helmet=input('enter hemet status:')
license=input('enter lincese sttaus:')
speed=int(input('enter a speed status:'))
if helmet=='yes' and license=='yes' and speed<80:
    print('no fine')
elif helmet=='yes' and license=='yes' and speed>80:
    print('heavy fine')
else:
    print('normal fine')