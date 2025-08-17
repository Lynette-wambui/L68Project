# Program to find all sub-strings
print("Use this code to find all the substrings in a word:")

def printSubStrings(set, SetSize):

    # Find total elements possible in the string
    
    outer = 0
    inner = 0
    
    for outer in range(SetSize):
        for inner in range(outer + 1, SetSize + 1):
            # Check if inner bit in the outer is set If set then print inner element from set
            print(set[outer:inner])
            
        

set = str(input("Enter a word: "))


printSubStrings(set, len(set))












# Step 1: Ask the user for the base number
base = int(input("Enter the base number: "))

# Step 2: Ask the user for the exponent(power)
exp = int(input("Enter the power: "))

# Step 3: Start result as 1 (because multiplying by 1 doesn't changre the number)
result = 1

# Step 4: Multiply the base 'exp' number of times
for i in range(exp):
    print("Step", i + 1, ":", result, "*", base) # Showeach step
    result = result * base

# Step 5: Show the final result
print("\nFinal Answer: ")
print(base, "to the power", exp, "is", result) 




# Function to flip a single digit
def flip_digit(digit):
    if digit == "0":
        return "9"
    elif digit == "1":
        return "8"
    elif digit == "2":
        return "7"
    elif digit == "3":
        return "6"
    elif digit == "4":
        return "5"
    elif digit == "5":
        return "4"
    elif digit == "6":
        return "3"
    elif digit == "7":
        return "2"
    elif digit == "8":
        return "1"
    elif digit == "9":
        return "0"
    else:
        return digit

# Main program
num = input("Enter any number (0-9 digits): ")

flipped = ""
for d in num:
    flipped += flip_digit(d)

print("Flipped number is: ", flipped)





# Program to find the number of bits needed to be swapped to make two numbers equal

def totalFlips(number1, number2):

    # Variavble to count flips required
    flips = 0

    # Get the last bit of both numbers and check of both are same if yes no flip required else flip is required
    while(number1 > 0 or number2 > 0):
        t1 = (number1 & 1)
        t2 = (number2 & 1)
        if(t1 != t2):
            flips += 1
        
        # Right shift both numbers
        number1>>=1
        number2>>=1

    return flips

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

print("\nNumber of flips needed: ", totalFlips(number1, number2))



# Program to find power set of a set

import math;

def printPowerSet(set, SetSize):

    # Find total elements possible in the power set
    PowerSetSize = (int) (math.pow(2, SetSize));
    outer = 0;
    inner = 0;
    
    for outer in range(0, PowerSetSize):
        for inner in range(0, SetSize):
            # Check if inner bit in the outer is set If set then print inner element from set
            if((outer & (1 << inner)) > 0):
                print(set[inner], end = "")
        print("")

size = int(input("Enter array size: "))

set = []
for i in range(0,size):
    n = int(input("Enter element: "))
    set.append(n)

printPowerSet(set, len(set))
