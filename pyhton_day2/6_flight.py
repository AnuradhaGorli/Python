ticket = input("Enter ticket availability : ")
passport = input("Enter passport availability: ")
luggage = float(input("Enter luggage weight: "))
if ticket == "yes" and passport == "yes" and luggage < 30:
    print("Boarding Allowed")
else:
    print("Boarding Denied")