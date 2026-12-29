import math

# For Exercise 3 on the 30 Days of Python challenge.

print("Enter coordinates for two points to find the distance between them.")

cord1X = input("Enter Cord #1 X: ")
cord1Y = input("Enter Cord #1 Y: ")
cord2X = input("Enter Cord #2 X: ")
cord2Y = input("Enter Cord #2 Y: ")

print("Cord #1:", cord1X, ", ", cord1Y, "Cord #2:", cord2X,", ", cord2Y)

distance = ((int(cord1X) - int(cord2X))**2 + (int(cord1Y) - int(cord2Y))**2)**0.5

print("Distance:", int(distance))