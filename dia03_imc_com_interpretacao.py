# Dia 3 - if / elif / else: IMC com interpretação

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

bmi = weight / (height ** 2)
print(f"Your BMI is {round(bmi, 1)}")

if bmi < 18.5:
    print("You are underweight")
elif bmi < 25:
    print("You have a normal weight")
elif bmi < 30:
    print("You are overweight")
else:
    print("You are obese")
