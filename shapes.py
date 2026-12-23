import math
class Shape:
 def find_area(S):
    pass

class Square(Shape):

 def __init__(S, side):
     S.side = side

 def find_area(S):
     return S.side * S.side

class Triangle(Shape):

 def __init__(S, base, height):
     S.base = base
     S.height = height

 def find_area(S):
     return 0.5 * S.base * S.height

class Circle(Shape):

  def __init__(S, radius):
     S.radius = radius

  def find_area(S):
     return math.pi * S.radius * S.radius

s = Square(float(input("Enter the side of the square: ")))
t = Triangle(float(input("Enter the base of the triangle: ")), float(input("Enter the height of the triangle: ")))
c = Circle(float(input("Enter the radius of the circle: ")))

print("Area of Square is:", s.find_area())
print("Area of Triangle is:", t.find_area())
print("Area of Circle is:", c.find_area())