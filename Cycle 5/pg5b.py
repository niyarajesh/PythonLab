# Style 2: selective import of modules (and an alias)
from graphics import circle
from graphics.graphics3d import sphere as sph

print("Circle area        :", round(circle.area(7), 2))
print("Circle perimeter   :", round(circle.perimeter(7), 2))
print("Sphere area        :", round(sph.area(7), 2))
print("Sphere perimeter   :", round(sph.perimeter(7), 2))
