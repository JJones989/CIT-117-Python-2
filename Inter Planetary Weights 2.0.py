# Name: Jason Jones
# Assignment: Planetary Weights Dictionaries
# Reflection:
# I liked learning how dictionaries can store related data in a clean way.
# I struggled a little with getting the loops and formatting exactly right.
# Working with dictionaries and pickling was interesting and helped me understand data storage.
# Two things I learned:
# 1. How to save and load data using pickle.
# 2. How to format output neatly using f-strings.

import pickle

def main():

    # Surface Gravity Factors dictionary
    dictSurfaceGravityJJ = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Earth": 1.00,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 1.06,
        "Uranus": 0.92,
        "Neptune": 1.19,
        "Pluto": 0.06
    }

    # Try to load previous history
    try:
        with open("JJPlanetaryWeights.db", "rb") as fFileJJ:
            dictPlanetHistoryJJ = pickle.load(fFileJJ)
    except:
        dictPlanetHistoryJJ = {}

    # Ask user if they want to see history
    sShowHistoryJJ = input("Would you like to see the history (Y/N)? ")

    if sShowHistoryJJ.lower() == "y":
        print("\nPrevious Entries:")
        for sNameJJ, dictWeightsJJ in dictPlanetHistoryJJ.items():
            print(f"\n{sNameJJ}'s Solar System's Weights:")
            for sPlanetJJ, fWeightJJ in dictWeightsJJ.items():
                print(f"{sPlanetJJ:10} {fWeightJJ:10.2f}")

    # Main loop for new entries
    while True:
        sNameJJ = input("\nEnter a unique name (blank to exit): ")

        if sNameJJ == "":
            break

        # Ensure unique name (case-insensitive)
        if sNameJJ.lower() in (name.lower() for name in dictPlanetHistoryJJ.keys()):
            print("That name already exists. Please enter a different name.")
            continue

        # Get Earth weight with validation
        while True:
            try:
                fEarthWeightJJ = float(input("Enter Earth Weight: "))
                break
            except:
                print("Invalid number. Please try again.")

        # Dictionary for this person's planetary weights
        dictPersonWeightsJJ = {}

        # Compute weights for each planet
        for sPlanetJJ, fFactorJJ in dictSurfaceGravityJJ.items():
            fPlanetWeightJJ = fEarthWeightJJ * fFactorJJ
            dictPersonWeightsJJ[sPlanetJJ] = fPlanetWeightJJ

        # Add to history
        dictPlanetHistoryJJ[sNameJJ] = dictPersonWeightsJJ

        # Output formatted results
        print(f"\n{sNameJJ}'s Solar System's Weights:")
        for sPlanetJJ, fWeightJJ in dictPersonWeightsJJ.items():
            print(f"{sPlanetJJ:10} {fWeightJJ:10.2f}")

    # Save updated history
    with open("JJPlanetaryWeights.db", "wb") as fFileJJ:
        pickle.dump(dictPlanetHistoryJJ, fFileJJ)

# Run program
main()
