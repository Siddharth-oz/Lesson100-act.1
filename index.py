import numpy as np
dice_sides=int(input("enter the number of sides of dice(6/12)-"))
die=range(1,dice_sides)
num_rolls=int(input("ENter number of times u want to roll the dice-"))
results=np.random.choice(die,size = num_rolls,replace=True)
print(results)