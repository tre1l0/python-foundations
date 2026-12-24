targeted = int(input("How many businesses do you want to reach a day?"))
researched = int(input("How many businesses have you researched today?"))

remaining = targeted - researched 
percentage = researched / targeted
percentage = percentage * 100

print (f"{remaining} remaining. {percentage}% complete.")
