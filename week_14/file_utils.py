import random


def read_random_value(file_path):
    values = []
    with open(file_path, "r", encoding="utf-8-sig") as file:
        for line in file:
            value = line.strip()
            if value:
                values.append(value)
    if not values:
        raise ValueError(f"Fail on tühi: {file_path}")
    return random.choice(values)
