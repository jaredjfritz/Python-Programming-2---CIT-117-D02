# Jared Fritz
# Interplanetary Weights
# I liked figuring out how to properly load and dump the dictionary data on to a seperate file. I think it's very cool that the data stays between
# every time the program runs.
# 
# I struggled with getting the program to work correctly when the .db file did not exist. I kept unintentionally erasing the history when I was
# trying to display it!
# 
# I liked working with dictionaries and pickling. I think it helped me understand how programs store data better.
#
# I learned 1. how to properly create a file when it doesn't exist, and 2. how to organize data within dictionaries, specifically dictionaries 
# within dictionaries
import pickle


def main():
    dictGravityFactorJF = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }


    #Main loop
    while(True):
        #Input history file to dictionary
        bfileExistsJF = True
        try:
            inputFileJF = open("jfPlanetaryWeights.db", "rb")
        except FileNotFoundError:
            dictPlanetHistoryJF = {}
            bfileExistsJF = False
        
        if bfileExistsJF:
            dictPlanetHistoryJF = pickle.load(inputFileJF)
            inputFileJF.close()


        #Display history?
        if input("Would you like to see the program history? (y/N): ").strip().casefold() == "y":
            if dictPlanetHistoryJF == {}:
                print("No history available.")
            else:
                for key in dictPlanetHistoryJF.keys():
                    print(f"{key.capitalize()}, here are your weights on our Solar System's planets.")
                    printDictionary(dictPlanetHistoryJF[key])


        #Input loop
        while(True):
            sNameJF = input("Enter your name (leave blank to exit): ").strip()
            if sNameJF == "":
                print("Exiting program...")
                return
            elif sNameJF.casefold() in dictPlanetHistoryJF.keys():
                print("Name already exists in program history!")
                continue

            try:
                fWeightJF = float(input("Enter your weight (on Earth): "))
            except ValueError:
                print("Invalid weight entered!")
                continue

            dictPersonWeightsJF = {}
            for key in dictGravityFactorJF:
                dictPersonWeightsJF[key] = fWeightJF * dictGravityFactorJF[key]

            break


        #Output history to file
        dictPlanetHistoryJF.update({sNameJF.lower(): dictPersonWeightsJF})
        outputFileJF = open("jfPlanetaryWeights.db", "wb")
        pickle.dump(dictPlanetHistoryJF, outputFileJF)
        outputFileJF.close()


        #Display results
        print(f"{sNameJF.capitalize()}, here are your weights on our Solar System's planets.")
        printDictionary(dictPersonWeightsJF)



def printDictionary(_dictJF):
    for key in _dictJF.keys():
        print(f"Weight on {key}: {_dictJF[key]:10.2f}")


main()