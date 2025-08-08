def calculate_bmi(weight, height):
    """Calculate BMI using formula: weight / (height^2)"""
    bmi = weight / (height ** 2)
    return bmi

def main():
    print(" BMI Calculator")
    try:
        weight = float(input("Enter your weight (in kg): "))
        height = float(input("Enter your height (in meters): "))

        bmi = calculate_bmi(weight, height)
        print(f"\nYour BMI is: {bmi:.2f}")

        # Interpret BMI result
        if bmi < 18.5:
            print(" Category: Underweight")
        elif 18.5 <= bmi < 24.9:
            print(" Category: Normal weight")
        elif 25 <= bmi < 29.9:
            print(" Category: Overweight")
        else:
            print("Category: Obese")

    except ValueError:
        print(" Please enter valid numbers for weight and height.")

if __name__ == "__main__":
    main()
