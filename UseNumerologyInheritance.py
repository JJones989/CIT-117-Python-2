from NumerologyLifePathDetails import NumerologyLifePathDetails

def main():
    name = input("Please Enter Your Name: ").strip()
    dob = input("Please Enter Your DOB (MM-DD-YYYY): ").strip()

    # Create object using the subclass
    n = NumerologyLifePathDetails(name, dob)

    print("\n--- Numerology Results ---")
    print("Client Name:", n.Name)
    print("Client DOB:", n.Birthdate)
    print("Life Path:", n.LifePath)
    print("Life Path Description:", n.LifePathDescription)
    print("Attitude:", n.Attitude)
    print("Birthday:", n.BirthDay)
    print("Personality:", n.Personality)
    print("Power Name:", n.PowerName)
    print("Soul:", n.Soul)

main()
