import math 
import random
import numpy as np
import names
import time



def createLover():
    # gender of one of the lover 
    # 0.0-0.50 = Woman
    # 0.51-1.0 = man
    gender = round(random.uniform(0.0,1.0),2)
    # Interest to the other lover
    # Determines how likely they are to try to romance the other lover
    # Can degrade
    interest = round(random.uniform (0,100))
    
    if gender > .50:
        name = names.get_first_name(gender='male')
    else:
        name = names.get_first_name(gender ='female')
    
    
    return name, gender, interest 
class Lover():
    def __init__(self, name, gender, interest):
        # name
        self.name = name
        # gender of the lover
        self.gender = gender
        # interest
        self.interest = interest
    
def main():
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
            print("A year has paseed with" lover1.name, "and", lover2.name, "not in love...")
        
        # Ticks down on the days
        daysRemaining -=1
        
        
    print("==============================")
    print("END OF PROGRAM")
if __name__ == "__main__":
    main()