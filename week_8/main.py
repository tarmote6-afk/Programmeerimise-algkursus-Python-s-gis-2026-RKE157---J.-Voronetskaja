from pathlib import Path

from fight import calculate_hit
from read_from_file import read_data


DATA_DIR = Path(__file__).resolve().parent / "data"


def main():
    """Run one round and announce the winner."""
    hero = read_data(DATA_DIR / "heroes.txt")
    villain = read_data(DATA_DIR / "villains.txt")
    hero_weapon = read_data(DATA_DIR / "weapons.txt")
    villain_weapon = read_data(DATA_DIR / "weapons.txt")

    hero_hit = calculate_hit(hero, hero_weapon)
    villain_hit = calculate_hit(villain, villain_weapon)

    print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
    print(f"{villain} uses {villain_weapon} and hits with power {villain_hit}.")

    if hero_hit > villain_hit:
        print(f"{hero} saves the day!")
    elif villain_hit > hero_hit:
        print(f"{villain} and the Dark Side win!")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    main()
