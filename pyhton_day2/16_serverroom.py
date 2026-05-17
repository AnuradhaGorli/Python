idcard = input("ID card status: ")
fingerprint = input("Fingerprint status: ")
alevel = int(input("Access level: "))

if idcard == "yes" and fingerprint == "yes" and alevel > 5:
    print("Access Granted")
else:
    print("Access Restricted")