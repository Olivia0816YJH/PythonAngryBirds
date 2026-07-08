def to_pygame(p, surface):
    return int(p.x), int(-p.y + surface.get_height())

def to_pymunk(x, y, surface):
    return x, -(y - surface.get_height())