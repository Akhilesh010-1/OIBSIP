# OIBSIP Task 2 - BMI Calculator

print("===== BMI CALCULATOR =====")

# Take weight from user
while True:
    try:
        weight = float(input("Enter your weight in kg: "))

        if weight <= 0:
            print("Please enter a positive weight.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Take height from user
while True:
    try:
        height = float(input("Enter your height in metres: "))

        if height <= 0:
            print("Please enter a positive height.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Calculate BMI
bmi = weight / (height ** 2)

# Check BMI category
if bmi < 18.5:
    category = "Underweight"

elif bmi < 25:
    category = "Normal"

elif bmi < 30:
    category = "Overweight"

else:
    category = "Obese"

# Display result
print("\n===== YOUR BMI RESULT =====")
print("Your BMI is:", round(bmi, 2))
print("Your Category is:", category)

print("===========================")