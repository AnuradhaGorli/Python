marks = float(input("Enter marks: "))
attendance = float(input("Enter attendance: "))
income = float(input("Enter family income: "))

if marks >= 85 and attendance >= 90 and income < 300000:
    print("Scholarship Approved")
else:
    print("Scholarship Rejected")