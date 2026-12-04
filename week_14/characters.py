import random


class Character:
    def __init__(self, name, weapon):
        self.name = name
        self.weapon = weapon
        self.hp = len(name) + 10

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)

    def hit(self, other, damage):
        if damage == 0:
            print(f"{other.name} dodges {self.name}'s attack.")
            return
        if damage > other.hp:
            print("CRITICAL HIT")
        other.take_damage(damage)
        print(f"{self.name} uses {self.weapon} for {damage} damage.")
        print(f"{other.name}: {other.hp} HP")


class Hero(Character):
    def attack(self, other):
        damage = random.randint(0, len(self.weapon))
        self.hit(other, damage)
        if damage > 0 and random.randint(1, 4) == 1:
            health_before = self.hp
            self.hp = min(len(self.name) + 10, self.hp + 2)
            if self.hp > health_before:
                print(f"{self.name} recovers {self.hp - health_before} HP.")


class Villain(Character):
    def attack(self, other):
        max_damage = len(self.weapon) + 3
        if self.hp <= 5:
            max_damage += 4
        damage = random.randint(0, max_damage)
        self.hit(other, damage)
