def validate_kitchen_dimensions(width, height, depth):
    if width <= 0 or height <= 0 or depth <= 0:
        raise ValueError("Размеры должны быть положительными")
    return True