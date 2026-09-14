import math

# Ask for the coordinates of the two points
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

# Calculate the distance using the distance formula
distance = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))

# Display the result rounded to 2 decimal places
print(f"\nThe distance between the two points is: {distance:.2f}")

# Reflection:
# Using the math library makes the program more practical because its efficient, already tested.
# sqrt() and pow() make the distance calculation easier and shorter.
# Without the library, I would have to write the mathematical operations
# for square roots and powers myself.
# instead of coding from scratch, it saves time and prevents errors.

#Short note:
#The distance formula is a mathematical tool used to find the exact distance between two points on a coordinate plane.
