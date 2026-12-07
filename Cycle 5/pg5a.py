# Style 1: import the module with its full package path
import graphics.rectangle
import graphics.graphics3d.cuboid

print("Rectangle area     :", graphics.rectangle.area(5, 3))
print("Rectangle perimeter:", graphics.rectangle.perimeter(5, 3))
print("Cuboid area        :", graphics.graphics3d.cuboid.area(2, 3, 4))
print("Cuboid perimeter   :", graphics.graphics3d.cuboid.perimeter(2, 3, 4))
