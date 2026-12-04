from pathlib import Path

from characters import Hero, Villain
from file_utils import read_random_value


DATA_DIR = Path(__file__).resolve().parent / "data"


def main():
    hero = Hero(
        read_random_value(DATA_DIR / "heroes.txt"),
        read_random_value(DATA_DIR / "weapons.txt"),
    )
    villain = Villain(
        read_random_value(DATA_DIR / "villains.txt"),
        read_random_value(DATA_DIR / "weapons.txt"),
    )

    print(f"{hero.name} ({hero.hp} HP) vs {villain.name} ({villain.hp} HP)")
    while hero.is_alive() and villain.is_alive():
        hero.attack(villain)
        if villain.is_alive():
            villain.attack(hero)

    if hero.is_alive():
        print("Hero saves the day.")
    else:
        print("Dark Side wins.")


if __name__ == "__main__":
    main()
