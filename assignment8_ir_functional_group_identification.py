# Assignment 8: IR Functional Group Identification
# The values/ranges below are taken from the assignment's sample data.

print("IR Functional Group Identification")
print("----------------------------------")
print("1. Enter an IR peak value")
print("2. Exit")

choice = input("Enter your choice (1 or 2): ").strip()

if choice == "1":
    peak = float(input("Enter IR peak/wavenumber in cm^-1: "))

    # Sample data from the assignment:
    # 1700 cm^-1       -> C=O
    # 3200 to 3600     -> O-H
    # 2850 to 3000     -> C-H

    if peak == 1700:
        print("Probable functional group: C=O (Carbonyl)")
    elif 3200 <= peak <= 3600:
        print("Probable functional group: O-H (Hydroxyl)")
    elif 2850 <= peak <= 3000:
        print("Probable functional group: C-H")
    else:
        print("No matching functional group found in the assignment's sample data.")

elif choice == "2":
    print("Program closed.")

else:
    print("Invalid choice. Please run the program again and select 1 or 2.")
