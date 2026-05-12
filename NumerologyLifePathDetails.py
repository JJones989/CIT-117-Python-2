#Jason Jones
# I liked the challenge of this assignment because it better allowed me to understand inheritance and properties, 
# and once everything worked I felt accomplished.
# I struggled the most with learning how to convert traditional getter methods into Python properties using decorators.
# One thing I could have done differently is start by planning out the structure of the subclass before coding.
# 1. I learned how to use inheritance.
# 2. I learned how to replace getter methods with Python Properties.

from Numerology import Numerology

class NumerologyLifePathDetails(Numerology):

    def __init__(self, Name, DateOfBirth):
        # call the parent constructor
        super().__init__(Name, DateOfBirth)

    # Properties replacing getters
    @property
    def Name(self):
        return super().getName()

    @property
    def Birthdate(self):
        return super().getBirthdate()

    @property
    def Attitude(self):
        return super().getAttitude()

    @property
    def BirthDay(self):
        return super().getBirthDay()

    @property
    def LifePath(self):
        return super().getLifePath()

    @property
    def Personality(self):
        return super().getPersonality()

    @property
    def PowerName(self):
        return super().getPowerName()

    @property
    def Soul(self):
        return super().getSoul()

    # Life Path Description
    def getLifePathDescription(self):
        lp = self.LifePath

        descriptions = {
            1: "The Independent: Wants to work and think for themselves.",
            2: "The Mediator: Avoids conflict and seeks love and harmony.",
            3: "The Performer: Enjoys music, art, performing, and attention.",
            4: "The Teacher/Truth Seeker: Honest, grounded, and meant to mentor others.",
            5: "The Adventurer: Loves travel, meeting people, and thrives as an extrovert.",
            6: "The Inner Child: Nurturing, youthful, and often meant to be a parent.",
            7: "The Naturalist: Connected to nature, water, and spiritual exploration.",
            8: "The Executive: Drawn to money, power, and leadership.",
            9: "The Humanitarian: Helps others and learns through life’s challenges.",
            #  11 and 22 are Master Numbersbut no special titles.
            11: "Master Number 11",
            22: "Master Number 22"
        }

        return descriptions.get(lp, "No description available.")

    @property
    def LifePathDescription(self):
        return self.getLifePathDescription()
