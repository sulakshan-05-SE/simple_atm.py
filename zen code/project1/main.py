
# Weight Converter

weight = float(input("Enter the weight: "))
unit = input("Kilogram or pound? (K or L): ").upper()

# Conversion

if unit == "K":
    weight = weight * 2.205
    unit = "lbs"
    print(f"The weight in lbs is {weight} {unit}")

elif unit == "L":
    weight = weight / 2.205
    unit = "kgs"
    print(f"The weight in kgs is {weight} {unit}")

else:
    print(f"{unit} is not valid")
