# Add up the readings, but skip every -1 (the sensor was off).
# Print the total.
readings = [12, -1, 8, 20, -1, 5]
total = 0
for reading in readings:
     if reading == -1:
      continue
     total += reading
     print(f"Total: {total}")
    
    



