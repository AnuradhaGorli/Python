salary = float(input("Enter salary: "))
creditscore = float(input("Enter credit score: "))
experience = int(input("Enter experience: "))

if salary > 50000 and creditscore > 750 and experience > 3:
    print("Loan Approved")
elif salary > 30000 and creditscore > 650:
    print("Loan Under Review")
else:
    print("Loan Rejected")