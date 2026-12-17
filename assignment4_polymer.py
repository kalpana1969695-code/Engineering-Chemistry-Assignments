# Assignment 4: Polymer Classification and Identification
# Engineering Chemistry - Semester I

polymers = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)", "type": "Thermoplastic",
        "monomers": "Vinyl chloride", "properties": "Chemical resistant, durable, good electrical insulation.",
        "uses": "Pipes, cable insulation, flooring and fittings."
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate)", "type": "Thermoplastic",
        "monomers": "Methyl methacrylate", "properties": "Transparent, lightweight and weather resistant.",
        "uses": "Acrylic sheets, lenses, signboards and vehicle light covers."
    },
    "teflon": {
        "name": "Teflon (PTFE)", "type": "Thermoplastic",
        "monomers": "Tetrafluoroethylene", "properties": "Non-stick, chemically inert and heat resistant.",
        "uses": "Non-stick coatings, seals, gaskets and chemical equipment."
    },
    "nylon-6": {
        "name": "Nylon-6", "type": "Thermoplastic",
        "monomers": "Caprolactam", "properties": "Strong, abrasion resistant and good wear resistance.",
        "uses": "Fibres, gears, bearings and engineering components."
    },
    "nylon-6,6": {
        "name": "Nylon-6,6", "type": "Thermoplastic",
        "monomers": "Hexamethylenediamine and adipic acid", "properties": "Strong, tough and abrasion resistant.",
        "uses": "Textile fibres, tyre cords, gears and machine parts."
    },
    "polyester": {
        "name": "Polyester (commonly PET)", "type": "Thermoplastic",
        "monomers": "Ethylene glycol and terephthalic acid", "properties": "Strong, lightweight and wrinkle resistant.",
        "uses": "Textile fibres, packaging bottles and films."
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-formaldehyde resin (Bakelite)", "type": "Thermosetting",
        "monomers": "Phenol and formaldehyde", "properties": "Hard, heat resistant and good electrical insulator.",
        "uses": "Electrical switches, plugs, handles and laminates."
    },
    "urea-formaldehyde resin": {
        "name": "Urea-formaldehyde resin", "type": "Thermosetting",
        "monomers": "Urea and formaldehyde", "properties": "Hard, rigid and good surface finish.",
        "uses": "Plywood adhesives, particle boards and moulded household items."
    },
    "buna-n": {
        "name": "Buna-N (Nitrile rubber)", "type": "Elastomer (synthetic rubber)",
        "monomers": "1,3-butadiene and acrylonitrile", "properties": "Good oil, fuel and abrasion resistance.",
        "uses": "Oil seals, fuel hoses, gaskets and gloves."
    },
    "buna-s": {
        "name": "Buna-S (Styrene-butadiene rubber)", "type": "Elastomer (synthetic rubber)",
        "monomers": "1,3-butadiene and styrene", "properties": "Good abrasion resistance and flexibility.",
        "uses": "Vehicle tyres, footwear soles and conveyor belts."
    }
}

biodegradable = {
    "pla": "Polylactic acid (PLA): biodegradable polymer made from lactic acid; used in packaging and some 3D-printing materials.",
    "phb": "Polyhydroxybutyrate (PHB): biodegradable polyester made by microorganisms; used in packaging and biomedical research.",
    "starch": "Starch-based polymer: biodegradable material used in compostable packaging and bags.",
    "cellulose": "Cellulose: natural biodegradable polymer used in paper, textiles and films."
}

def identify_polymer():
    name = input("\nEnter polymer name: ").strip().lower()
    if name in polymers:
        p = polymers[name]
        print("\nPOLYMER DETAILS")
        print("Name:", p["name"])
        print("Classification:", p["type"])
        print("Monomer(s):", p["monomers"])
        print("Important properties:", p["properties"])
        print("Engineering applications:", p["uses"])
    else:
        print("Polymer not found in the given list. Try the names shown in the menu.")

def show_biodegradable():
    print("\nBIODEGRADABLE POLYMERS")
    for key, description in biodegradable.items():
        print(f"- {key.upper()}: {description}")

while True:
    print("\nPOLYMER IDENTIFICATION SYSTEM")
    print("1. Identify a polymer")
    print("2. Show included polymer names")
    print("3. Show biodegradable polymers")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        identify_polymer()
    elif choice == "2":
        print("\nNames to enter:")
        for key in polymers:
            print("-", key)
    elif choice == "3":
        show_biodegradable()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
