# Assignment 5: Periodic Properties and Electronic Configuration
# Engineering Chemistry - Semester I

# Aufbau filling order
orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
]

# Common ground-state exceptions
exceptions = {
    24: [("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),("4s",1),("3d",5)],  # Chromium
    29: [("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),("4s",1),("3d",10)] # Copper
}

symbols = [
    "", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca"
]
names = [
    "", "Hydrogen", "Helium", "Lithium", "Beryllium", "Boron", "Carbon",
    "Nitrogen", "Oxygen", "Fluorine", "Neon", "Sodium", "Magnesium",
    "Aluminium", "Silicon", "Phosphorus", "Sulfur", "Chlorine", "Argon",
    "Potassium", "Calcium"
]

def get_configuration(atomic_number):
    if atomic_number in exceptions:
        return exceptions[atomic_number]

    remaining = atomic_number
    configuration = []
    for orbital, capacity in orbitals:
        if remaining <= 0:
            break
        electrons = min(remaining, capacity)
        configuration.append((orbital, electrons))
        remaining -= electrons
    return configuration

def describe_element(z):
    config = get_configuration(z)
    config_text = " ".join(f"{orbital}^{count}" for orbital, count in config)

    # Period is the highest principal shell number occupied.
    period = max(int(orbital[0]) for orbital, count in config if count > 0)

    # The final occupied subshell determines the block.
    last_orbital = config[-1][0]
    block = last_orbital[-1] + "-block"

    if block == "d-block":
        category = "Transition element"
    elif block == "f-block":
        category = "Inner-transition element"
    else:
        category = "Representative element"

    # For s- and p-block elements, valence electrons are in the outermost shell.
    # For d/f elements, this simple program reports outermost-shell electrons.
    outer_electrons = sum(count for orbital, count in config
                          if int(orbital[0]) == period)

    print("\nELEMENT DETAILS")
    if z <= 20:
        print("Element:", names[z], f"({symbols[z]})")
    print("Atomic number:", z)
    print("Electronic configuration:", config_text)
    print("Period:", period)
    print("Block:", block)
    print("Valence electrons (outermost shell):", outer_electrons)
    print("Classification:", category)

def show_first_20():
    print("\nFIRST 20 ELEMENTS")
    print(f"{'Z':<4}{'Symbol':<8}{'Element':<14}{'Configuration':<38}{'Valence e-'}")
    print("-" * 78)
    for z in range(1, 21):
        config = get_configuration(z)
        config_text = " ".join(f"{orbital}^{count}" for orbital, count in config)
        period = max(int(orbital[0]) for orbital, count in config if count > 0)
        valence = sum(count for orbital, count in config if int(orbital[0]) == period)
        print(f"{z:<4}{symbols[z]:<8}{names[z]:<14}{config_text:<38}{valence}")

print("ELECTRONIC CONFIGURATION AND PERIODIC PROPERTIES")
while True:
    print("\n1. Find an element")
    print("2. Display database of first 20 elements")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        try:
            z = int(input("Enter atomic number (1 to 118): "))
            if 1 <= z <= 118:
                describe_element(z)
            else:
                print("Please enter an atomic number from 1 to 118.")
        except ValueError:
            print("Please enter a whole number.")
    elif choice == "2":
        show_first_20()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
