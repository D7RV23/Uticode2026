#import math 
import random
#import numpy as np
import names
#import time


def createLover():
    # gender of one of the lover 
    # 0.0-0.50 = Woman
    # 0.51-1.0 = man
    gender = round(random.uniform(0.0,1.0),2)
    # Interest to the other lover
    # Determines how likely they are to try to romance the other lover
    # Can degrade
    interest = round(random.uniform (0,100))
    
    # Generates a random name with the names library
    # Depends on the gender determined earlier
    if gender > .50:
        name = names.get_first_name(gender='male')
    else:
        name = names.get_first_name(gender ='female')
        
    return name, gender, interest 
def clamp(x):
    # prevents overflow of interest
    return max(0, min(100, x))

def randomEvent(lover1, lover2):
    #takes both the lover objects and sees if there will be a random event occuring in a given day

    # the random events 
    events = [
        ("Paid for each others lunch", 5, 2),
        ("Helped each other at work", 5, 2),
        (f"Was told an unsavory joke by {lover2.name}" , random.randint(-15,-5), 0),
        (f"Was told an unsavory joke by {lover1.name}", random.randint(-15, -5), 1),
        (f"Told a funny joke to {lover2.name}", random.randint(5, 15), 0),
        (f"Told a funny joke to {lover1.name}", random.randint(5, 15), 1),
        ("Saw each other in public", 3, 2),
        ("Went to a show", 15, 2),
        ("Went for a hike", 5, 2),
        ("Shared an awkward silence", -5, 2),
        ("Got lunch together", 5, 2),
        ("Went to see a movie", random.randint(5,10), 2),
        (f"Liked {lover2.name} clothes", 5,0),
        (f"Liked {lover1.name} clothes", 5,1),
        ("Complemented each other", 5,2),
    ]

    # only 20% of days have an event
    if random.random() > 0.20:
        return
    # Setup both text for output, boost of interest, and given targets
    text, boost, target = random.choice(events)
    
    # Targets 
    # 0 for lover 1
    # 1 for lover 2
    # 2 for both
    # Will print out also the text for the output
    if target in (0,0):
        lover1.interest = clamp(lover1.interest + boost)
        print(f"{lover1.name} {text} ({boost:+})")
    if target in (1,1):
        lover2.interest = clamp(lover2.interest + boost)
        print(f"{lover2.name} {text} ({boost:+})")
    if target in (2,2):
        lover1.interest = clamp(lover1.interest + boost)
        lover2.interest = clamp(lover2.interest + boost)
        print(f"{lover1.name} and {lover2.name} {text} ({boost:+})")

class Lover():
    # class for the lovers

    # constructor for the given lover object 
    # Meant to be filled with the createLover() function though values can be manually set
    def __init__(self, name, gender, interest):
        # name
        self.name = name
        # gender of the lover
        self.gender = gender
        # interest
        self.interest = interest
    
def main():
    # Main funct
    
    # either of the lovers have a year to propose to each one
    daysRemaining = 365
    # inRomance bool. set to true while the loop is ongoing
    inRomance = True
    # making the 2 lovers
    name1, gender1, interest1 = createLover()
    lover1 = Lover(name1,gender1,interest1+10)

    name2, gender2,interest2 = createLover()
    lover2 = Lover(name2,gender2,interest2+10)
    
    # DEBUG pritning vals
    # print(lover1.name, lover1.gender , lover1.interest)
    print("Will" , lover1.name, "and",lover2.name , "Fall in love under a year?")

    while inRomance == True:
        # print(f"Days remaining:{daysRemaining}")
        # Daily interest Decay
        lover1.interest = max(0, lover1.interest - random.randint(0, 2))
        lover2.interest = max(0, lover2.interest - random.randint(0, 2))
        
        # Random event funct ( will increase or decrease interest)
        randomEvent(lover1,lover2)        
        
        # Sucess one lover proposes or both their interest are 95)
        # code would go here for it
        if lover1.interest + lover2.interest > 190:
           print(lover1.name,"and",lover2.name,"Fall in Love!")
           break       
        
        # Failstate 1 both the lovers comined interest falls below 10
        if lover1.interest + lover2.interest < 10:
            print(lover1.name,"and",lover2.name,"drifter appart...")
            inRomance=False
        # Failstate 2 days of the year run out
        if daysRemaining == 0:
            print("A year has paseed with", lover1.name, "and", lover2.name, "not in love...")
            inRomance=False
        
        # Ticks down on the days
        daysRemaining -=1
        
        
    print("==============================")
    print("END OF PROGRAM")

if __name__ == "__main__":
    main()
