# Jared Fritz
# Numerology Inheritance
# I liked playing around with inheritance while making the new class. In this case, it ended up being pretty simple.
# 
# I struggled with going back to the initial Numerology class and making it more efficient based on feedback. While
# I think I did a good job reducing redundancy, it was a little tricky figuring out how to do that with examples
# that weren't explicitly given to me.
#
# Decoration is a great tool for writing cleaner, easier to read code especially for getters and setters since often
# you don't have to pass through any arguments.
#
# I learned 1. how to make my classes more efficient and less redundant and 2. how to properly initialize a child
# object through using the super function.
from NumerologyLifePathDetails import NumerologyLifePathDetails

def main():
    sNameJF = ""
    sDOBJF = ""
    while (sNameJF == ""):
        sNameJF = input("Enter your full name: ")
    while(not isValidDateFormat(sDOBJF)):
        sDOBJF = input("Enter your date of birth (mm-dd-yyyy): ")
    
    objNumeJF = NumerologyLifePathDetails(sNameJF, sDOBJF)
    print(f"Client Name: {objNumeJF.Name}",
          f"\nClient DOB: {objNumeJF.BirthDate}",
          f"\nLife Path Number: {objNumeJF.LifePath}",
          f"\nLife Path Description: {objNumeJF.LifePathDescription}",
          f"\nBirth Day Number: {objNumeJF.BirthDay}",
          f"\nAttitude Day Number: {objNumeJF.Attitude}",
          f"\nSoul Number: {objNumeJF.Soul}",
          f"\nPersonality Number: {objNumeJF.Personality}",
          f"\nPower Name Number: {objNumeJF.PowerName}")


def isValidDateFormat(sDateJF):
    if len(sDateJF) != 10:
        return False
    
    i = 0
    for char in sDateJF:
        if not char.isdigit() and i == 2 or i == 5:
            if char != "-" and char != "/":
                return False
        else:
            if not char.isdigit():
                return False
        i += 1
    return True


#run program
main()