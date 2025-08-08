def length_converter():
    print("\n Length Converter (Kilometers ↔ Miles)")
    km = float(input("Enter value in kilometers: "))
    miles = km * 0.621371
    print(f"{km} km = {miles:.2f} miles")

def temperature_converter():
    print("\n Temperature Converter (Celsius ↔ Fahrenheit)")
    celsius = float(input("Enter value in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")

def weight_converter():
    print("\n Weight Converter (Kilograms ↔ Pounds)")
    kg = float(input("Enter value in kilograms: "))
    pounds = kg * 2.20462
    print(f"{kg} kg = {pounds:.2f} lbs")

def main():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Length (km ↔ miles)")
        print("2. Temperature (°C ↔ °F)")
        print("3. Weight (kg ↔ lbs)")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            length_converter()
        elif choice == "2":
            temperature_converter()
        elif choice == "3":
            weight_converter()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print(" Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
