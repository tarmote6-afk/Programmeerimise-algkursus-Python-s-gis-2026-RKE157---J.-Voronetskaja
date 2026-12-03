import random


def calculate_hit(name, weapon):
    """Add the character's name length to a random weapon bonus."""
    return len(name) + random.randint(0, len(weapon))
