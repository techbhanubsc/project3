print("Welcome to Treasure Island.\nYour mission is to find the treasure.")
user_choice=input("Type 'left' or 'right'\n")
if user_choice=="left":
    swim_or_wait=input("You have come to a lake\nYou have two options whether to swim or go by boat\n")
    if swim_or_wait=="boat":
        print("You have arrived at the island unharmed.There is a house with 3 doors.")
        door_color=input("One red,one yellow and one blue.Which color do you choose?\n")
        if door_color=="yellow":
            print("You win")
        else:
            print("You have choosed a wrong move,You have lost an treasure")
    else:
        print("You have choosed a wrong move,You have lost an treasure")
        
else:
    print("You have choosed a wrong move,You have lost an treasure")
