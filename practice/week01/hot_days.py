# Count how many temperatures are above 30. Print the count.
temperatures = [28, 31, 35, 30, 33, 25]
above = 0
for temp in temperatures:
    if temp > 30:
        above += 1
        print(above)