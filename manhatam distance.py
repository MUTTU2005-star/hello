def manhattan_distance(point1, point2):
    """
    Calculate the Manhattan distance between two points.
    
    Args:
        point1 (tuple): Coordinates of the first point (x1, y1)
        point2 (tuple): Coordinates of the second point (x2, y2)

    Returns:
        int: Manhattan distance
    """
    return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])

# Example usage
p1 = (3, 5)
p2 = (1, 9)
distance = manhattan_distance(p1, p2)
print("Manhattan Distance:", distance)
