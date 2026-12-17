# Assignment 6: Wavelength to Frequency Conversion
# Input wavelength in micrometres (micrometres = microns).

SPEED_OF_LIGHT = 3.0e8  # metres per second

wavelength_um = float(input("Enter wavelength in micrometres (um): "))

if wavelength_um <= 0:
    print("Error: Wavelength must be greater than zero.")
else:
    # Convert micrometres to metres for frequency calculation.
    wavelength_m = wavelength_um * 1e-6
    frequency = SPEED_OF_LIGHT / wavelength_m

    # 1 micrometre = 1e-4 centimetre.
    # Wavenumber is the reciprocal of wavelength in centimetres.
    wavenumber = 1e4 / wavelength_um

    print("\n--- Results ---")
    print(f"Frequency = {frequency:.4e} Hz")
    print(f"Wavenumber = {wavenumber:.2f} cm^-1")
