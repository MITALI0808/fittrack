def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)

    if bmi < 18.5:
        status = "Underweight"
    elif bmi < 25:
        status = "Normal"
    elif bmi < 30:
        status = "Overweight"
    else:
        status = "Obese"

    return bmi, status


weight = 70
height = 1.75

bmi, status = calculate_bmi(weight, height)

print("Weight:", weight, "kg")
print("Height:", height, "m")
print("BMI:", round(bmi, 2))
print("Status:", status)
