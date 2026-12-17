# Assignment 1: Water Analysis and Hardness Calculation
# Engineering Chemistry - Semester I

print("WATER QUALITY ANALYSIS PROGRAM")
print("--------------------------------")

sample_volume = float(input("Enter volume of water sample (mL): "))
edta_volume = float(input("Enter volume of EDTA consumed (mL): "))
edta_molarity = float(input("Enter molarity of EDTA (mol/L): "))

if sample_volume <= 0 or edta_volume < 0 or edta_molarity < 0:
    print("Please enter positive sample volume and non-negative EDTA values.")
else:
    # Formula given in the assignment
    hardness = (edta_volume * edta_molarity * 100000) / sample_volume
    print(f"\nTotal hardness = {hardness:.2f} mg/L (ppm) as CaCO3")

    if hardness < 60:
        category = "Soft water"
    elif hardness < 120:
        category = "Moderately hard water"
    elif hardness < 180:
        category = "Hard water"
    else:
        category = "Very hard water"

    print("Water category:", category)

    print("\nPERCENTAGE CONTRIBUTION OF HARDNESS")
    temporary = float(input("Enter temporary hardness (mg/L as CaCO3): "))
    permanent = float(input("Enter permanent hardness (mg/L as CaCO3): "))
    total = temporary + permanent

    if temporary < 0 or permanent < 0:
        print("Hardness values cannot be negative.")
    elif total == 0:
        print("Both hardness values are zero; percentage cannot be calculated.")
    else:
        temp_percent = temporary / total * 100
        perm_percent = permanent / total * 100
        print(f"Temporary hardness contribution = {temp_percent:.2f}%")
        print(f"Permanent hardness contribution = {perm_percent:.2f}%")
