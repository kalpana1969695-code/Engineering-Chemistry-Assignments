# Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)
# Beer-Lambert Law: A = epsilon * c * l
# Therefore: c = A / (epsilon * l)
# If epsilon is in L mol^-1 cm^-1 and path length is in cm,
# concentration is obtained in mol/L.

absorbance = float(input("Enter absorbance (A): "))
epsilon = float(input("Enter molar absorptivity (epsilon): "))
path_length = float(input("Enter path length in cm (l): "))

if epsilon <= 0:
    print("Error: Molar absorptivity must be greater than zero.")
elif path_length <= 0:
    print("Error: Path length must be greater than zero.")
elif absorbance < 0:
    print("Error: Absorbance cannot be negative.")
else:
    concentration = absorbance / (epsilon * path_length)

    print("\n--- Result ---")
    print(f"Concentration = {concentration:.6g} mol/L")
