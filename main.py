from Numerology import Numerology

def main():
    name = input("Please Enter Your Name: ")
    dob = input("Please Enter Your DOB (MM-DD-YYYY): ")
    n = Numerology(name, dob)

    print("Client Name:", n.getName())
    print("Client DOB:", n.getBirthdate())
    print("Life Path:", n.getLifePath())
    print("Attitude:", n.getAttitude())
    print("Birthday:", n.getBirthDay())
    print("Personality:", n.getPersonality())
    print("Power Name:", n.getPowerName())
    print("Soul:", n.getSoul())

main()
