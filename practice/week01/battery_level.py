# Ask for the battery percentage (a whole number).
# Above 80: Full. Above 20: OK. Anything else: Charge now.

battery_per = int(input("What percent is your phone at? "))

if battery_per > 80:
    print("full")
elif battery_per > 20: 
    print("ok")
else:
    print("charge now!")
