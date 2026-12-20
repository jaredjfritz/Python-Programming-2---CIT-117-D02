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
class Numerology:
    
    def __init__(self, sNameJF, sDOBJF):
        self.__sNameJF = sNameJF
        self.__sDOBJF = sDOBJF
        sParsedDateJF = self.__parseDate()
        iInterpretedVowelsJF, iInterpretedConsinantsJF = self.__interpretName()
        self.__iAttitudeJF = self.__reduceDigit(int(sParsedDateJF[0:4]))
        self.__iBirthDayJF = self.__reduceDigit(int(sParsedDateJF[2:4]))
        self.__iLifePathJF = self.__reduceDigit(int(sParsedDateJF[0:9]))
        self.__iPersonalityJF = self.__reduceDigit(iInterpretedConsinantsJF)
        self.__iSoulJF = self.__reduceDigit(iInterpretedVowelsJF)
        self.__iPowerNameJF = self.__reduceDigit(self.__iPersonalityJF + self.__iSoulJF)


    @property
    def Name(self):
        return self.__sNameJF


    @property
    def BirthDate(self):
        return self.__sDOBJF


    @property
    def Attitude(self):
        return self.__iAttitudeJF


    @property
    def BirthDay(self):
        return self.__iBirthDayJF


    @property
    def LifePath(self):
        return self.__iLifePathJF


    @property
    def Personality(self):
        return self.__iPersonalityJF


    @property
    def Soul(self):
        return self.__iSoulJF


    @property
    def PowerName(self):
        return self.__iPowerNameJF


    def __parseDate(self):
        sDOBJF = self.__sDOBJF.replace("-", "")
        sDOBJF = sDOBJF.replace("/", "")
        return sDOBJF


    def __interpretName(self):
        iVowelSumJF = 0
        iConsinantSumJF = 0
        for char in self.__sNameJF:
            if char.isalpha():
                if self.__isVowel(char):
                    iVowelSumJF += ((ord(char.upper()) - 65) % 9 + 1)
                else:
                    iConsinantSumJF += ((ord(char.upper()) - 65) % 9 + 1)
        return iVowelSumJF, iConsinantSumJF


    def __isVowel(self, sCharJF):
        for char in "aeiou":
            if sCharJF == char:
                return True
        return False


    def __reduceDigit(self, iNumJF):
        while(len(str(iNumJF)) > 1):
            iNumJF = (iNumJF % 10) + (iNumJF // 10)
        return iNumJF


class NumerologyLifePathDetails(Numerology):
    
    def __init__(self, sNameJF, sDOBJF):
        super().__init__(sNameJF, sDOBJF)
        self.__lDescriptions = ["The Independant: Wants to work/think for themselves.",
                               "The Mediator: Avoids conflict and wants love and harmony.",
                               "The Performer: Likes music, art and to perform or get attention.",
                               "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful.",
                               "The Adventurer: Likes to travel and meet others, often an extrovert.",
                               "The Inner Child: Is meant to be a parent and/or one that is young at heart.",
                               "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality.",
                               "The Executive: Gravitates to money and power.",
                               "The Humanitarian: Helps others and/or experiences pain and learns the hard way."
                               ]
        self.__sLifePathDescription = self.__lDescriptions[super().LifePath - 1]

    
    @property
    def LifePathDescription(self):
        return self.__sLifePathDescription