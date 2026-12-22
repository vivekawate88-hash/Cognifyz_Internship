
# Temperature Converter

def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit


def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius


while True:

    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        c = float(input("Enter temperature in Celsius: "))

        result = celsius_to_fahrenheit(c)

        print("Temperature in Fahrenheit:", round(result, 2), "°F")

    elif choice == '2':
        f = float(input("Enter temperature in Fahrenheit: "))

        result = fahrenheit_to_celsius(f)

        print("Temperature in Celsius:", round(result, 2), "°C")

    elif choice == '3':
        print("Thank you for using Temperature Converter!")
        break

    else:
        print("Invalid choice! Please try again.")
