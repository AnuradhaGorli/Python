age = int(input("Enter age: "))
day = input("Enter day: ")
member = input("Membership available: ")
if age < 18 and member == "yes" and day == "Sunday":
    print("50% Discount")
elif member == "yes":
    print("25% Discount")
else:
    print("No Discount")