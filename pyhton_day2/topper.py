s1=int(input('enter a s1:'))
s2=int(input('enter a s2:'))
s3=int(input('enter a s3:'))
t_marks=s1+s2+s3
if t_marks>=270:
    print('topper')
elif t_marks>=180:
    print('average')
else:
    print('needs improvement')