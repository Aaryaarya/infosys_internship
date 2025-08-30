# Triangle
# area → 1/2 * base * height
# perimeter → sum of 3 sides a+b+c

base = 5
height = 4
side1 = 5
side2 = 6
side3 = 7

area_triangle = 0.5 * base * height
print("Area of triangle =", area_triangle)  # 10.0

perimeter_triangle = side1 + side2 + side3
print("Perimeter of triangle =", perimeter_triangle)  # 18

# Rectangle
# area → length * width
# perimeter → 2 * (length + width)

length = 8
width = 5

area_rectangle = length * width
print("Area of rectangle =", area_rectangle)  # 40

perimeter_rectangle = 2 * (length + width)
print("Perimeter of rectangle =", perimeter_rectangle)  # 26

# Example using input
# Triangle
a = float(input("Enter side1 of triangle: "))
b = float(input("Enter side2 of triangle: "))
c = float(input("Enter side3 of triangle: "))
h = float(input("Enter height of triangle: "))
base = float(input("Enter base of triangle: "))

area = 0.5 * base * h
perimeter = a + b + c

print("Triangle area =", area)
print("Triangle perimeter =", perimeter)

# Rectangle
l = float(input("Enter length of rectangle: "))
w = float(input("Enter width of rectangle: "))

area = l * w
perimeter = 2 * (l + w)

print("Rectangle area =", area)
print("Rectangle perimeter =", perimeter)
