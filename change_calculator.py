# EXERCISE 2: CHANGE CALCULATOR
# This page is only the plan. You type the code yourself, in the empty space under each step.
#
# WHAT IT DOES
#   You type an amount in cents. It tells you which coins to hand back, with as few coins as
#   possible, like a cashier.
#
# TRY IT WITH
#   67 cents  ->  Quarters: 2   Dimes: 1   Nickels: 1   Pennies: 2
#   0 cents   ->  0 of everything
#
# GOOD TO KNOW
#   Two signs do all the work. // asks "how many times does it fit?" and % asks "what's left
#   over?". For example, 17 // 5 is 3, and 17 % 5 is 2.
#
# THE BOXES (VARIABLES) YOU'LL MAKE
#   cents      the amount the person types
#   left       how many cents you still have to hand out
#   quarters   how many 25s
#   dimes      how many 10s
#   nickels    how many 5s
#   pennies    how many 1s

# Step 1: Ask for the amount in cents. Turn it into a whole number, and put it in cents. (Tools:
#         input and int)

cents = int(input("how many cents do you have? "))

# Step 2: How many times does 25 fit into cents? Put that in quarters.
quarters = cents // 25

# Step 3: What's left over after the quarters? Put that in left.

left = cents % 25

# Step 4: How many times does 10 fit into left? Put that in dimes.
dimes = left // 10

# Step 5: What's left over now? Put that in left again. The old number in it gets replaced.
left = left % 10

# Step 6: How many times does 5 fit into left? Put that in nickels.
nickels = left // 5

# Step 7: What's left over after the nickels? Those are the pennies.
pennies = left % 5

# Step 8: Show all four, each on its own line, with its name in front: Quarters: 2
print(f"You have {quarters} quarters")
print(f"You have {dimes} dimes")
print(f"You have {nickels} nickels")
print(f"You have {pennies} pennies")
