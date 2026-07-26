def calculate_bmi(weight_kg, height_m):
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive numbers.")
    return weight_kg / (height_m ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def read_positive_float(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
            if number <= 0:
                print("Please enter a value greater than zero.")
                continue
            return number
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("BMI Calculator")
    print("Enter your weight in kilograms and height in metres.")
    while True:
        weight = read_positive_float("Weight (kg): ")
        height = read_positive_float("Height (m): ")
        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)
        print(f"\nYour BMI is {bmi:.2f}. Category: {category}\n")

        again = input("Calculate another BMI? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye.")
            break


if __name__ == "__main__":
    main()
