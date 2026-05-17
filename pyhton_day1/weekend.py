import datetime
today=datetime.datetime.today().weekday()
if today==5 or today==6:
    print('weekend')
else:
    print('not')