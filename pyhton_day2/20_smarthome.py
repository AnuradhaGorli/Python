door = input("Door status : ")
camera = input("Camera status: ")
alarm = input("Alarm status: ")

if door == "yes" and camera == "yes" and alarm == "yes":
    print("Home Secure")
else:
    print("Security Warning")