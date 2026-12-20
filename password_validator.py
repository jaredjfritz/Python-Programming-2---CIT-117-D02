# Jared Fritz
# Password Validator
# My favorite part about this assignment waas figuring out how to check all requirements for the password (especially the later ones). It was tricky 
# to find something that worked, but also wasn't too verbose.
#   
# The hardest part of this assignment was figuring out how efficient this needed to be coded. I'm happy with how it turned out, but I was considering some
# weird stuff like putting the whole alphabet in a string to check for lowercase and uppercase letters to try and make my function use the most effecient
# possible. I decided against that because it would've been too convoluted.
#
# I reduced redundancy by trying to create minimal variables. When it came to the functions though, I thought it would be better to make it clear what each
# one does rather than make one convoluted function that checks everything.
#
# I learned: 1. That sometimes you have to comprimise some redundancy for readability, and 2. to double check that your strings are lowercase when you are
# comparing them!


def main():
    sNameJF = input("Enter your first and last name: ").strip()
    sInitialsJF = getInitials(sNameJF)

    bIsValidPassJF = False
    while(not bIsValidPassJF):
        sPasswordJF = input("Enter your password: ").strip()
        bIsValidPassJF = True #is true unless proven otherwise

        #length check
        if len(sPasswordJF) < 8 or len(sPasswordJF) > 11:
            bIsValidPassJF = False
            print("Password must be between 8 and 12 characters.")

        #'pass' check
        if sPasswordJF[0:4].casefold() == "pass":
            bIsValidPassJF = False
            print("Password can't start with Pass.")

        #upper check
        if not hasUpper(sPasswordJF):
            bIsValidPassJF = False
            print("Password must contain at least 1 uppercase letter.")

        #lower check
        if not hasLower(sPasswordJF):
            bIsValidPassJF = False
            print("Password must contain at least 1 lowercase letter.")

        #number check
        if not hasNumber(sPasswordJF):
            bIsValidPassJF = False
            print("Password must contain at least 1 number.")

        #special check
        if not hasSpecial(sPasswordJF):
            bIsValidPassJF = False
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^")

        #initials check
        if sInitialsJF in sPasswordJF.casefold() :
            bIsValidPassJF = False
            print("Password must not contain user initials.")

        #duplicate check
        if hasDuplicate(sPasswordJF):
            bIsValidPassJF = False
        
        print()
    
    print("Password is valid and OK to use.")


def getInitials(_sNameJF):
    _sInitialsJF = ""
    _sWordsJF = _sNameJF.split()
    for word in _sWordsJF:
        _sInitialsJF += word[0]
    
    return _sInitialsJF.lower()


def hasUpper(_sStringJF):
    for char in _sStringJF:
        if char.isupper():
            return True
    return False


def hasLower(_sStringJF):
    for char in _sStringJF:
        if char.islower():
            return True
    return False


def hasNumber(_sStringJF):
    for char in _sStringJF:
        if char.isdigit():
            return True
    return False


def hasSpecial(_sStringJF):
    _sSpecialsJF = "!@#$%^"
    for charSpecial in _sSpecialsJF:
        for charString in _sStringJF:
            if charString == charSpecial:
                return True
    return False


def hasDuplicate(_sStringJF):
    lDupes = []
    _sStringJF = _sStringJF.lower()

    for char in _sStringJF:
        if _sStringJF.count(char) > 1 and char not in lDupes:
            lDupes.append(char)
    
    if len(lDupes) == 0:
        return False
    else:
        print("These characters appear more than once:")
        for char in lDupes:
            print(char + ": " + str(_sStringJF.count(char)) + " times.")
        return True
           

#run program
main()