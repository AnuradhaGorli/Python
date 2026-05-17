'''username=input('enter a username:')
passw=input('enter a password:')
otp=input('enter a otp:')
if username=='jhon' and passw=='jhon123' and otp=='123':
    print('valid')
else:
    print('not valid')'''

users=[['jhon','j123','123'],
['mercy','m234','234'],
['tony','t567','567']]
username=input('enter a username:')
passw=input('enter a password:')
otp=input('enter a otp:')
if [username,passw,otp]in users:
    print('success')
else:
    print('fail')