import random
import math
import matplotlib.pyplot as plt

print("I pray that this works")

def roll_dice(numb_dice):
    return [random.randint(1, 6) for i in range(numb_dice)]

def check_yahtzee(roll):
    """Return True when a 5-dice roll is a Yahtzee (all dice are the same)."""
    return len(roll) == 5 and len(set(roll)) == 1

numb_yatzees = 0
yahtzee_average_over_time = []
rolls = []
average_over_time = []
roll_sums = []

yatzee = int(input("Do you want to play yatzee? (1 for yes, 0 for no) "))
if yatzee == 1:
    numb_dice = 5
    numb_rolls = int(input("How many times would you like to roll the dice? "))
else:
    numb_rolls = int(input("How many times would you like to roll the dice? "))
    numb_dice = int(input("How many dice would you like to roll? "))





for i in range(numb_rolls):
    roll = roll_dice(numb_dice)
    roll_sum = sum(roll)
    rolls.append(roll)
    roll_sums.append(roll_sum)
    average_over_time.append(sum(roll_sums) / len(roll_sums))

    if i < 20:
        print("Rolling the dice...")
        print("You rolled:", roll)
        print("This is roll number", i+1)
        print("Sum of this roll:", roll_sum)
    elif i == 20:
        print("Rolling the dice... (stopping detailed output now)")
        print("Sum of the last roll:", roll_sum)
    elif (i + 1) % 100000 == 0:
        print(f"Rolled {i+1} times so far...")
        print("Sum of the last roll:", roll_sum)
    
    if yatzee == 1:
        if check_yahtzee(roll):
            print("Congratulations! You have got Yahtzee! on roll number", i + 1)
            numb_yatzees += 1
    
    yahtzee_average_over_time.append(numb_yatzees / (i + 1))

if roll_sums:
    counts, bins, patches = plt.hist(roll_sums, bins=range(numb_dice, numb_dice*6 + 2), align='left', edgecolor='black', alpha=0.6)
    plt.title("Histogram of Dice Rolls")
    plt.xlabel("Total Dice Value")
    plt.ylabel("Frequency")

    # Gaussian fit overlay
    mean = sum(roll_sums) / len(roll_sums)
    variance = sum((x - mean) ** 2 for x in roll_sums) / (len(roll_sums) - 1 if len(roll_sums) > 1 else 1)
    sigma = math.sqrt(variance)

    x_values = [bins[0] + i * 0.1 for i in range(int((bins[-1] - bins[0]) * 10) + 1)]
    if sigma > 0:
        y_values = [
            (1 / (sigma * math.sqrt(2 * math.pi))) * math.exp(-0.5 * ((x - mean) / sigma) ** 2) * len(roll_sums)
            for x in x_values
        ]
        plt.plot(x_values, y_values, color='red', linewidth=2, label='Gaussian fit')
        plt.legend()
    else:
        print("Gaussian fit skipped because all roll values are identical or there is only one roll.")
    plt.show()

    plt.plot(average_over_time)
    plt.title("Live average roll over time")
    plt.xlabel("number of rolls")
    plt.ylabel("Average value of rolls")
    plt.show()

    if yatzee == 1:
        plt.plot(yahtzee_average_over_time)
        plt.title("Average Yahtzee Rate Over Time")
        plt.xlabel("number of rolls")
        plt.ylabel("Yahtzee Rate (fraction)")
        plt.show()

else:
    print("No rolls were recorded, so plots are skipped.")

print(f"Number of Yahtzees rolled: {numb_yatzees}")
