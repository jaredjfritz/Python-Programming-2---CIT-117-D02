# Jared Fritz
# Numerology Classes
# I liked building the class methods and playing with recursion.
# 
# I struggled with both breaking up the name into values, and many small bugs that I spent way too long fixing
#
# The planetary weights assignment could be rewritten so that each planet belongs to a planet class and each different planet is an object.
#
# I learned 1. how to link python files together, and 2. how to properly create class methods.
class Numerology:
    
    dictLetterValues = {'a':1, 'b':2, 'c':3, 'd':4, 'e':5, 'f':6, 'g':7, 'h':8, 'i':9,
                        'j':1, 'k':2, 'l':3, 'm':4, 'n':5, 'o':6, 'p':7, 'q':8, 'r':9,
                        's':1, 't':2, 'u':3, 'v':4, 'w':5, 'x':6, 'y':7, 'z':8}
    
    def __init__(self, sNameJF, sDOBJF):
        self.sNameJF = sNameJF
        self.sDOBJF = sDOBJF


    def getName(self):
        return self.sNameJF


    def getBirthdate(self):
        return self.sDOBJF


    def getAttitude(self):
        return self.__reduceDigit(self.__parseDate(0, 4))


    def getBirthDay(self):
        return self.__reduceDigit(self.__parseDate(2, 4))


    def getLifePath(self):
        return self.__reduceDigit(self.__parseDate(0, 9))


    def getPersonality(self):
        return self.__reduceDigit(self.__parseName(False))


    def getPowerName(self):
        return self.__reduceDigit(self.getPersonality() + self.getSoul())


    def getSoul(self):
        return self.__reduceDigit(self.__parseName(True))


    def __parseDate(self, _iStartIndexJF, _iEndIndexJF):
        sDOBJF = self.sDOBJF.replace("-", "")
        sDOBJF = sDOBJF.replace("/", "")
        return sDOBJF[_iStartIndexJF:_iEndIndexJF]


    #only does consinants unless vowel mode is true
    def __parseName(self, _bVowelModeJF):
        _sLowerNameJF = self.sNameJF.lower()
        _iSumJF = 0
        for char in _sLowerNameJF:
            if _bVowelModeJF and self.__isVowel(char) or not _bVowelModeJF and not self.__isVowel(char):
                _iSumJF += self.dictLetterValues.setdefault(char, 0)
        return str(_iSumJF)


    def __isVowel(self, _sCharJF):
        for char in "aeiou":
            if _sCharJF == char:
                return True
        return False


    def __reduceDigit(self, _sNumJF):
        _iSumJF = 0
        for char in _sNumJF:
            _iSumJF += int(char)
        _sNumJF = str(_iSumJF)

        if len(_sNumJF) > 1:
            return self.__reduceDigit(_sNumJF)
        return _sNumJF