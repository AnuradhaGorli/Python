pin = input("Enter PIN:")
correct_pin = input("Set correct PIN: ")
face = input("Face detection status: ")
fingerprint = input("Fingerprint status: ")

if pin == correct_pin and face == "yes" and fingerprint == "yes":
    print("Mobile Unlocked")
else:
    print("Access Denied")