import random

def get_random_from_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    return random.choice(lines)
