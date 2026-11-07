import math 
import random
import numpy as np
import names
import time
# inRomance bool. set to true while the loop is ongoing
inRomance = True


def createLover():
    # gender of one of the lover 
    # 0.0-0.50 = Woman
    # 0.51-1.0 = man
    gender = random.uniform(0.0,1.0)
    # Interest to the other lover
    # Determines how likely they are to try to romance the other lover
    # Can degrade
    interest = random.uniform (0,100)
    
    if gender > .50:
        name = names.get_first_name(gender='male')
    elif gender <.50:
        name = names.get_first_name(gender ='female')
    
    
    return gender, interest, name
class Lover():
    def __init__(self, name, gender, interest):
        # name
        self.name
        # gender of the lover
        self.gender
        # interest
        self.interest
    
def main():

    while inRomance == True:
        inRomance ==False:
if __name__ == "__main__":
    main()