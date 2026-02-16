# Temperature Conversion Program

temperature = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C for Celsius, F for Fahrenheit): ")

if unit.upper() == "C":
    # Convert Celsius to Fahrenheit
    converted = (temperature * 9/5) + 32
    print("Temperature in Fahrenheit:", converted)

elif unit.upper() == "F":
    # Convert Fahrenheit to Celsius
    converted = (temperature - 32) * 5/9
    print("Temperature in Celsius:", converted)

else:
    print("Invalid unit. Please enter C or F.")
