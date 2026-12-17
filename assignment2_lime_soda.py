# Assignment 2: Boiler Water Treatment and Softening
# Engineering Chemistry - Semester I

def calculate_chemicals():
    print("\nLIME-SODA PROCESS CALCULATOR")
    water_litres = float(input("Enter volume of water to be treated (litres): "))
    calcium = float(input("Enter calcium hardness (mg/L as CaCO3): "))
    magnesium = float(input("Enter magnesium hardness (mg/L as CaCO3): "))

    if water_litres <= 0 or calcium < 0 or magnesium < 0:
        print("Enter a positive water volume and non-negative hardness values.")
        return

    # Simplified theoretical calculation:
    # Lime as Ca(OH)2 = 0.74 x (Ca hardness + 2 x Mg hardness)
    # Soda ash as Na2CO3 = 1.06 x total hardness
    # Assumption: hardness values are expressed as CaCO3 and the simplified
    # classroom calculation treats the supplied hardness as requiring treatment.
    lime_mg_per_litre = 0.74 * (calcium + 2 * magnesium)
    soda_mg_per_litre = 1.06 * (calcium + magnesium)

    lime_total_g = lime_mg_per_litre * water_litres / 1000
    soda_total_g = soda_mg_per_litre * water_litres / 1000

    print("\nTHEORETICAL CHEMICAL REQUIREMENT")
    print(f"Lime requirement [Ca(OH)2] = {lime_mg_per_litre:.2f} mg/L")
    print(f"Soda requirement [Na2CO3] = {soda_mg_per_litre:.2f} mg/L")
    print(f"Total lime required = {lime_total_g:.2f} g")
    print(f"Total soda required = {soda_total_g:.2f} g")
    print(f"Total chemicals required = {lime_total_g + soda_total_g:.2f} g")
    print("\nNote: This is a simplified theoretical estimate. Exact lime-soda")
    print("requirements depend on the chemical forms of salts and alkalinity.")

def explain_methods():
    methods = {
        "1": ("Lime-Soda Process",
              "Lime and soda ash react with dissolved calcium and magnesium salts "
              "to form insoluble precipitates that can be removed by settling and filtration.",
              "Economical for large-scale treatment; removes both temporary and permanent hardness."),
        "2": ("Zeolite Process",
              "Sodium zeolite exchanges its sodium ions with calcium and magnesium ions in water.",
              "Simple operation; produces water with low residual hardness; zeolite can be regenerated with brine."),
        "3": ("Ion Exchange Process",
              "Cation and anion exchange resins remove dissolved ions from water.",
              "Produces highly demineralized water; suitable for high-purity water requirements.")
    }

    while True:
        print("\nWATER-SOFTENING METHODS")
        print("1. Lime-Soda process")
        print("2. Zeolite process")
        print("3. Ion Exchange process")
        print("4. Return to main menu")
        choice = input("Choose a method (1-4): ")

        if choice == "4":
            break
        elif choice in methods:
            name, principle, advantages = methods[choice]
            print(f"\n{name}")
            print("Working principle:", principle)
            print("Major advantages:", advantages)
        else:
            print("Invalid choice. Please choose 1, 2, 3 or 4.")

while True:
    print("\nMAIN MENU")
    print("1. Calculate lime and soda requirements")
    print("2. Compare water-softening methods")
    print("3. Exit")
    option = input("Enter your choice: ")

    if option == "1":
        calculate_chemicals()
    elif option == "2":
        explain_methods()
    elif option == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
