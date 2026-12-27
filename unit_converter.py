# EXERCISE 1: UNIT CONVERTER
# This page is only the plan. You type the code yourself, in the empty space under each step.
#
# WHAT IT DOES
#   You type miles, and it shows kilometers. Then you type Fahrenheit, and it shows Celsius.
#
# TRY IT WITH
#   5 miles         ->   8.045 kilometers
#   212 Fahrenheit  ->   100.0 Celsius
#   0 miles         ->   0.0 kilometers
#
# THE BOXES (VARIABLES) YOU'LL MAKE
#   miles        the number the person types
#   km           the answer in kilometers
#   fahrenheit   the second number the person types
#   celsius      the answer in Celsius


# ---------- Part 1: miles to kilometers ----------

# Step 1: Ask the person for the miles. Turn what they typed into a number, and put it in miles.
#         (Tools: input and float)
miles = float(input("How many miles did you drive? "))


# Step 2: One mile is 1.609 kilometers. So take the miles, multiply them by 1.609, and put the
#         result in km. (Times is written *)
km = miles * 1.609

# Step 3: Show km, with the word kilometers behind it. (Tool: print)

print(f"You drove {km} km")

# Run it now, before you go on. Is 5 miles the same as 8.045 kilometers?


# ---------- Part 2: Fahrenheit to Celsius ----------

# Step 1: Ask for the Fahrenheit the same way, and put the number in fahrenheit.
fah = float(input("What is the degrees outside? "))


# Step 2: First take 32 away. Then multiply by 5. Then divide by 9. Put the result in celsius. The
#         taking away has to happen first, so put round brackets around that part.
cel = (fah - 32) * 5 / 9

# Step 3: Show celsius, with the word Celsius behind it.
print(cel)
