#Jason Jones
#Assigment: Numerology Classes
#Reflection: I liked the challenge of this assigment. Figuring things out and finishing the assimgent made me feel like I improved significantly.
#I struggled with the numerology reduction rules. It was hard to learn Numerology while trying to make a working code.
#I could have had used classes by making the programs functoins live inside a class, forcing the main program to call it methods.
#2 things I learned this assigment
#1. I learned how to strucutre a pyrhon class and driver program.
#2. i also learned how numerology reduction works.

class Numerology:
    def __init__(self, sName, sDOB):
        # Store the name in uppercase with no surrounding spaces
        self.sName = sName.strip().upper()
        # Store the date of birth exactly as provided (expected format: MM-DD-YYYY)
        self.sDOB = sDOB.strip()

    def getName(self):
        # Simple getter for the cleaned-up name
        return self.sName

    def getBirthdate(self):
        # Simple getter for the date of birth string
        return self.sDOB

    def getAttitude(self):
        # Attitude number = month + day, then reduce
        iMonth = int(self._exrtactMonth())
        iDay = int(self._extractDay())
        iTotal = iMonth + iDay
        return self._reduceNumber(iTotal)

    def getBirthDay(self):
        # Birthday number = reduce the day of birth
        iDay = int(self._extractDay())
        return self._reduceNumber(iDay)

    def getLifePath(self):
        # Life Path = sum of all digits in the DOB, then reduce
        sDigits = self.sDOB.replace("-", "")
        iTotal = 0
        for ch in sDigits:
            iTotal += int(ch)
        return self._reduceNumber(iTotal)

    def getPersonality(self):
        # Personality number = sum of consonants only
        iTotal = self._Consonants()
        return self._reduceNumber(iTotal)

    def getPowerName(self):
        # Power Name = vowels + consonants (basically the full name)
        iTotal = self._Vowels() + self._Consonants()
        return self._reduceNumber(iTotal)

    def getSoul(self):
        # Soul number = vowels only
        iTotal = self._Vowels()
        return self._reduceNumber(iTotal)

    def _exrtactMonth(self):
        # Extract the month from MM-DD-YYYY
        return self.sDOB[0:2]

    def _extractDay(self):
        # Extract the day from MM-DD-YYYY
        return self.sDOB[3:5]

    def _extractYear(self):
        # Extract the year from MM-DD-YYYY
        return self.sDOB[6:10]

    def _reduceNumber(self, iNumber):
        # Reduce a number until it's a single digit or a master number (11 or 22)
        while not (iNumber < 10 or iNumber == 11 or iNumber == 22):
            sNumber = str(iNumber)
            iTotal = 0
            for ch in sNumber:
                iTotal += int(ch)
            iNumber = iTotal
        return iNumber

    def _letterNumConverter(self, sChar):
        # Convert a letter to its numerology value
        # Non-letters return 0
        if not ('A' <= sChar <= 'Z'):
            return 0
        elif sChar in "AJS":
            return 1
        elif sChar in "BKT":
            return 2
        elif sChar in "CLU":
            return 3
        elif sChar in "DMV":
            return 4
        elif sChar in "ENW":
            return 5
        elif sChar in "FOX":
            return 6
        elif sChar in "GPY":
            return 7
        elif sChar in "HQZ":
            return 8
        elif sChar in "IR":
            return 9
        return 0

    def _Vowels(self):
        # Add up the values of all vowels in the name
        iTotal = 0
        for ch in self.sName:
            if ch in "AEIOU":
                iTotal += self._letterNumConverter(ch)
        return iTotal

    def _Consonants(self):
        # Add up the values of all consonants in the name
        iTotal = 0
        for ch in self.sName:
            if ch.isalpha() and ch not in "AEIOU":
                iTotal += self._letterNumConverter(ch)
        return iTotal
