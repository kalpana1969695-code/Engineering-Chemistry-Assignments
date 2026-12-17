# Assignment 3: Lubricants and Their Properties
# Engineering Chemistry - Semester I
# Viscosity Index is estimated using the standard D2270-style L and H equations
# for the applicable viscosity range. For formal laboratory reporting, verify
# the result with the current ASTM D2270 tables/standard.

import math

def calculate_vi(v40, v100):
    if v40 <= 0 or v100 <= 0 or v40 < v100:
        raise ValueError("Viscosities must be positive, and viscosity at 40 C should be >= viscosity at 100 C.")

    y = v100
    # Approximate L and H values used in the D2270 calculation
    L = 0.8353 * y**2 + 14.67 * y - 216
    H = 0.1684 * y**2 + 11.85 * y - 97

    if L <= 0 or H <= 0 or L <= H or y <= 1:
        raise ValueError("These viscosity values are outside the range supported by this calculation.")

    if v40 <= H:
        # VI >= 100 calculation
        N = (math.log10(H) - math.log10(v40)) / math.log10(y)
        vi = ((10**N - 1) / 0.00715) + 100
    else:
        # VI below 100
        vi = 100 * (L - v40) / (L - H)

    return vi

def read_lubricant(label):
    print(f"\nEnter details for {label}")
    v40 = float(input("Kinematic viscosity at 40 C (cSt): "))
    v100 = float(input("Kinematic viscosity at 100 C (cSt): "))
    flash = float(input("Flash point (C): "))
    fire = float(input("Fire point (C): "))
    cloud = float(input("Cloud point (C): "))
    pour = float(input("Pour point (C): "))

    if min(v40, v100) <= 0:
        raise ValueError("Viscosity values must be greater than zero.")

    ratio = v40 / v100
    try:
        vi = calculate_vi(v40, v100)
        vi_text = f"{vi:.2f}"
    except ValueError as error:
        vi = None
        vi_text = f"Could not calculate: {error}"

    print(f"\n{label} RESULTS")
    print(f"Viscosity ratio (40 C / 100 C) = {ratio:.2f}")
    print("Estimated viscosity index (VI) =", vi_text)
    print(f"Flash point = {flash:.2f} C")
    print(f"Fire point = {fire:.2f} C")
    if fire > flash:
        print("Check: Fire point is higher than flash point (usual relationship).")
    else:
        print("Check: Fire point is not higher than flash point; please verify the readings.")
    print(f"Cloud point = {cloud:.2f} C")
    print(f"Pour point = {pour:.2f} C")
    return vi

print("LUBRICANT PROPERTY CALCULATOR")
print("--------------------------------")
try:
    vi1 = read_lubricant("Lubricant 1")
    vi2 = read_lubricant("Lubricant 2")

    print("\nCOMPARISON")
    if vi1 is not None and vi2 is not None:
        if vi1 > vi2:
            print("Lubricant 1 has the higher viscosity index.")
        elif vi2 > vi1:
            print("Lubricant 2 has the higher viscosity index.")
        else:
            print("Both lubricants have the same viscosity index.")
    else:
        print("Comparison could not be completed because one or both VI values were unavailable.")
except ValueError as error:
    print("Input error:", error)
