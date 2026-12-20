# Jared Fritz
# Numerology Classes
# I liked building the class methods and playing with recursion.
# 
# I struggled with both breaking up the name into values, and many small bugs that I spent way too long fixing
#
# The planetary weights assignment could be rewritten so that each planet belongs to a planet class and each different planet is an object.
#
# I learned 1. how to link python files together, and 2. how to properly create class methods.
from numerology import Numerology

def main():
    sNameJF = ""
    sDOBJF = ""
    while (sNameJF == ""):
        sNameJF = input("Enter your full name: ")
    while(not isValidDateFormat(sDOBJF)):
        sDOBJF = input("Enter your date of birth (mm-dd-yyyy): ")
    
    objNumeJF = Numerology(sNameJF, sDOBJF)
    print(f"Client Name: {objNumeJF.getName()}",
          f"\nClient DOB: {objNumeJF.getBirthdate()}",
          f"\nLife Path Number: {objNumeJF.getLifePath()}",
          f"\nBirth Day Number: {objNumeJF.getBirthDay()}",
          f"\nAttitude Day Number: {objNumeJF.getAttitude()}",
          f"\nSoul Number: {objNumeJF.getSoul()}",
          f"\nPersonality Number: {objNumeJF.getPersonality()}",
          f"\nPower Name Number: {objNumeJF.getPowerName()}")


def isValidDateFormat(_sDateJF):
    if len(_sDateJF) != 10:
        return False
    
    i = 0
    for char in _sDateJF:
        if i == 2 or i == 5:
            if char != "-" and char != "/":
                return False
        else:
            if not char.isdigit():
                return False
        i += 1
    return True

#run program
main()