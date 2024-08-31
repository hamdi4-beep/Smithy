def calculate_bmi(weight: float, height: float, weight_unit: str = "kg", height_unit: str = "m") -> float:
    if weight_unit == "lbs":
        weight = weight * 0.453592  # Convert pounds to kilograms
    elif weight_unit != "kg":
        raise ValueError("Invalid weight unit. Please use 'kg' or 'lbs'.")

    if height_unit == "in":
        height = height / 39.37  # Convert inches to meters
    elif height_unit == "cm":
        height = height / 100  # Convert centimeters to meters
    elif height_unit != "m":
        raise ValueError("Invalid height unit. Please use 'm', 'cm', or 'in'.")

    bmi = weight / (height * height)
    return bmi

weight_unit = input("Are you using pounds or kilograms? Please enter: kg or lbs: ")
weight = float(input("Please input your weight: "))
height_unit = input("Are you using meters, centimeters or inches? Please input m or cm or in: ")
height = float(input("Please input your height: "))

bmi = calculate_bmi(weight, height, weight_unit, height_unit)

def calculate_bmi_range(bmi : float):
    if bmi >= 18.5 and bmi <24.99:
        print(f"Your bmi is {bmi}, which puts you in the optimum bmi category")
    elif bmi >= 25 and bmi < 29.99:
        print(f"Your bmi is {bmi}, which puts you in the overweight category")
    elif bmi >= 30 and bmi < 34.99:
        print(f'Your bmi is {bmi} which puts you in the Class I Obesity category')
    elif bmi >= 35 and bmi < 39.99:
        print(f'Your bmi is {bmi}, which puts you in the Class II Obesity category')
    elif bmi >= 39.99:
        print(f'Your bmi is {bmi}, which puts you in the Class III Obesity category')
    else:
        print(f"Your bmi is {bmi}, which puts you in the underweight bmi category")

calculate_bmi_range(bmi)