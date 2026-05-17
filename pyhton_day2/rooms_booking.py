n_rooms=int(input('enter a num'))
n_days=int(input('enter a days'))
budget=int(input('enter budget'))
if n_rooms>=2 and n_days>3 and budget>50000:
    print("luxary Booking")
elif n_rooms>=1 and n_days>2 and budget>20000:
    print('Standard Booking')
else:
    print('Basic Booking')