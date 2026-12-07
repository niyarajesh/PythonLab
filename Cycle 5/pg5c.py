# Style 3: import * (uses __all__ defined in each __init__.py)
from graphics import *
from graphics.graphics3d import *

print("Rectangle area     :", rectangle.area(4, 6))
print("Circle perimeter   :", round(circle.perimeter(3), 2))
print("Cuboid area        :", cuboid.area(1, 2, 3))
print("Sphere area        :", round(sphere.area(3), 2))
