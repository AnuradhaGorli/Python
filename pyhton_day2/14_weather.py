temperature = float(input("Enter temperature: "))
wind = float(input("Enter wind speed: "))
rain = input("Rain status: ")

if temperature > 40 and wind > 50 and rain == "no":
    print("Heat Alert")
elif wind > 50 and rain == "yes":
    print("Storm Alert")
else:
    print("Normal Weather")