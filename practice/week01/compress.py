# size starts at 500. Each round it is cut in half.
# Count the rounds until size is below 50. Print the count.
size = 500
counter = 0
while size >= 50:
    size /= 2
    counter += 1
    print(counter)
    
