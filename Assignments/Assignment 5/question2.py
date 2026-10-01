# This function calculates the area and perimeter of a rectangle.
def rectangle_stats(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

# Ask the user for the length and width of the rectangle.
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

# Call the function and store the reutrned values.
area, perimeter = rectangle_stats(length, width)
  
# Display both results rounded to two decimal places.)
print(f"Area: {area:.2f}")
print(f"perimeter: {perimeter:.2f}")