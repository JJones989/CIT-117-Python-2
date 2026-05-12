# Jason Jones
# Password Validation Program
# Reflection answers go here in comments

def main():
    sNameJJ = input("What is your first and last name? ")

    # Extract initials
    sFirstJJ = sNameJJ[0].upper()
    iSpaceJJ = sNameJJ.find(" ")
    sLastJJ = sNameJJ[iSpaceJJ + 1].upper()
    sInitialsJJ = sFirstJJ + sLastJJ

    while True:
        sPasswordJJ = input("Enter New Password: ")

        # Length check
        if len(sPasswordJJ) < 8 or len(sPasswordJJ) > 12:
            print("Password must be between 8 and 12 characters.")
            continue

        # Cannot start with Pass or pass
        if sPasswordJJ.lower().startswith("pass"):
            print("Password can’t start with Pass.")
            continue

        # Cannot contain initials (case-insensitive)
        if sInitialsJJ in sPasswordJJ.upper():
            print("Password must not contain user initials.")
            continue

        # Character-type flags
        bHasUpperJJ = False
        bHasLowerJJ = False
        bHasDigitJJ = False
        bHasSymbolJJ = False
        sSymbolsJJ = "!@#$%^"

        for ch in sPasswordJJ:
            if ch.isupper():
                bHasUpperJJ = True
            elif ch.islower():
                bHasLowerJJ = True
            elif ch.isdigit():
                bHasDigitJJ = True
            elif ch in sSymbolsJJ:
                bHasSymbolJJ = True

        if not bHasUpperJJ:
            print("Password must contain at least 1 uppercase letter.")
            continue
        if not bHasLowerJJ:
            print("Password must contain at least 1 lowercase letter.")
            continue
        if not bHasDigitJJ:
            print("Password must contain at least 1 number.")
            continue
        if not bHasSymbolJJ:
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^.")
            continue

        # Repeated character check (case-insensitive)
        sLowerPassJJ = sPasswordJJ.lower()
        dCountsJJ = {}

        for ch in sLowerPassJJ:
            dCountsJJ[ch] = dCountsJJ.get(ch, 0) + 1

        bRepeatFoundJJ = False
        for ch, count in dCountsJJ.items():
            if count > 1:
                if not bRepeatFoundJJ:
                    print("These characters appear more than once:")
                    bRepeatFoundJJ = True
                print(f"{ch} appears {count} times")

        if bRepeatFoundJJ:
            continue

        print("Password is valid and OK to use.")
        break


main()
