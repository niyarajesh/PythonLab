def area(length, breadth, height):
    """Total surface area of a cuboid."""
    return 2 * (length * breadth + breadth * height + length * height)


def perimeter(length, breadth, height):
    """Perimeter = sum of all 12 edges."""
    return 4 * (length + breadth + height)
