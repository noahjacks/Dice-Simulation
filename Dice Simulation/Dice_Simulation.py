print("I pray that this works")
import random
import time
import matplotlib.pyplot as plt

#defining a function to roll a dice, which will return a random integer between 1 and 6
def roll1():
    return random.randint(1, 6)

#Creates lists to store the rolls and the average over time
rolls = []
average_over_time = []
#Defines average as the sum of the rolls divided by the number of rolls, with a check to avoid division by zero
average = sum(rolls) / len(rolls) if len(rolls) > 0 else 0
#Asks the user how many times they want to roll the dice and converts the input to an integer
numb_rolls = int(input("How many times would you like to roll the dice? "))
#Rolls the dice the specified number of times, appending each roll to the list and calculating the average over time
for i in range(numb_rolls):
    roll = roll1()
    rolls.append(roll)
    average_over_time.append(sum(rolls) / len(rolls))

    if i < 20:
        print("Rolling the dice...")
        print("You rolled a", roll)
        print("This is roll number", i+1)
    elif i == 20:
        print("Rolling the dice... (stopping detailed output now)")
    elif (i + 1) % 100000 == 0:
        print(f"Rolled {i+1} times so far...")


print("The rolls were:", rolls) if len(rolls) < 20 else print("The rolls were too many to display, but the average was:", sum(rolls) / len(rolls) if len(rolls) > 0 else 0)

#Plots the average roll over time as time progresses
def live_average_plot(numb_rolls, update_interval = 1):
    average_over_time= []
    for i in range(numb_rolls):
        roll = roll1()
        average_over_time.append(sum(average_over_time) / len(average_over_time) if len(average_over_time) > 0 else 0)
        time.sleep(update_interval)



plt.plot(average_over_time)
plt.title("Live Average Roll Over Time")
plt.xlabel("Number of Rolls")
plt.ylabel("Average Roll")
plt.show()

#Plots a histogram of the rolls, with appropriate labels and title
plt.hist(rolls, bins=range(1, 8), align='left', edgecolor='black')
plt.title("Histogram of Dice Rolls")
plt.xlabel("Dice Value")
plt.ylabel("Frequency")
plt.xticks(range(1, 7))
plt.show()

#Plots the average roll over time, with appropriate labels and title
plt.plot(average_over_time)
plt.title("Average Roll Over Time")
plt.xlabel("Number of Rolls")
plt.ylabel("Average Roll")
plt.axhline(y=3.5, color='r', linestyle='--', label='Expected Average (3.5)')
plt.legend()
plt.show()
