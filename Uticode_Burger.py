# Uticode Burger Code

burgers = int(input()) # Number of Burgers
ingredients = list(input()) # List of ingredients\
made_burgers = [] # [[burger 1], [burger 2], [burger 3], ...]
skip = 0
exists = False
num_of_buns = [x for x in ingredients if x == 'B']

buns = len(num_of_buns)
total_burgers = burgers
# Find locations of all buns
for i in ingredients: 
    if i == 'B': # Bun
        if buns > 0: # put the bottom bun
            made_burgers.append([i]) 
            burgers -= 1 # 3, 2, 1
            if burgers + 1 > 0:
                    print(burgers + 1)
            else:
                    print(0)
            buns -= 2
            exists = True
        else: # put the top bun
            made_burgers[total_burgers - (burgers + 1)].append(i) 
            if burgers + 1 > 0:
                    print(burgers + 1)
            else:
                    print(0)
            burgers += 1 # 1, 2, 3

    
    if exists:
        if i == 'C' and len(made_burgers[total_burgers - (burgers + 1)]) < 10: # Cheese
            if made_burgers[total_burgers - (burgers + 1)][-1] == 'M':
                made_burgers[total_burgers - (burgers + 1)].append(i)
                if burgers + 1 > 0:
                    print(burgers + 1)
                else:
                    print(0)
            else:
                print(0)
    
    
        if i == 'L' and len(made_burgers[total_burgers - (burgers + 1)]) < 10: # Lettuce
            for a in made_burgers[total_burgers - (burgers + 1)]:
                if a == 'M':
                    skip = 1
            if skip == 1:
                print(0)
                skip = 0
            else:
                made_burgers[total_burgers - (burgers + 1)].append(i)
                if burgers + 1 > 0:
                    print(burgers + 1)
                else:
                    print(0)


        if i == 'M' and len(made_burgers[total_burgers - (burgers + 1)]) < 10: # Meat
            if made_burgers[total_burgers - (burgers + 1)][-1] == 'M' or made_burgers[total_burgers - (burgers + 1)][-1] == 'C':
                made_burgers[total_burgers - (burgers + 1)].append(i)
                if burgers + 1 > 0:
                    print(burgers + 1)
                else:
                    print(0)
            for a in made_burgers[total_burgers - (burgers + 1)]:
                if a == 'M':
                    skip = 1
            if skip == 1:
                print(0)
                skip = 0
            else:
                made_burgers[total_burgers - (burgers + 1)].append(i)
                if burgers + 1 > 0:
                    print(burgers + 1)
                else:
                    print(0)


        if (i == 'P' or i == 'T') and len(made_burgers[total_burgers - (burgers + 1)]) < 10: # Pickles # Tomatoes
            if made_burgers[total_burgers - (burgers + 1)][-1] == 'B':
                print(0)
            else:
                made_burgers[total_burgers - (burgers + 1)].append(i)
                print(burgers + 1)

        if i == 'S': # Sauce
            if made_burgers[total_burgers - (burgers + 1)][-1] == 'B':
                made_burgers[total_burgers - (burgers + 1)].append(i)
                print(burgers + 1)
            else:
                print(0)


for burgs in range(total_burgers):
    print(made_burgers[burgs])
    skip = 0
    end_big_burg = burgs
    n = 1 
    while (burgs + n) < total_burgers:
        if made_burgers[burgs] == made_burgers[burgs + n]:
            end_big_burg = burgs + n
        else:
            n = total_burgers
    for b in made_burgers[burgs]:
        if b == 'M' and skip == 0:
            print(f"@ {total_burgers - burgs} {total_burgers - end_big_burg}")
            skip = 1
    
                                               
                                               
