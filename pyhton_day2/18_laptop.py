budget = int(input("Enter budget: "))
ram = int(input("Enter RAM: "))
storage = int(input("Enter storage: "))

if budget > 100000 and ram >= 16 and storage >= 512:
    print("Gaming Laptop")
elif budget > 50000 and ram >= 8:
    print("Office Laptop")
else:
    print("Basic Laptop")