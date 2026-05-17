speed = float(input("Enter speed score: "))
fitness = float(input("Enter fitness score: "))
discipline = float(input("Enter discipline score: "))

if speed > 80 and fitness > 80 and discipline > 80:
    print("Selected")
elif speed > 60 and fitness > 60:
    print("Waiting List")
else:
    print("Rejected")