import random

class Character:
    def __init__(self, name, weapon):
        self.name = name
        self.weapon = weapon
        self.hp = len(name) + 10

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0


class Hero(Character):
    def attack(self, other):
        damage = random.randint(0, len(self.weapon))

        if damage == 0:
            print(f"{self.name} attacks, but {other.name} dodges!")
            return

        if damage > other.hp:
            print(f"{self.name} makes a CRITICAL HIT with {self.weapon}!")
        else:
            print(f"{self.name} attacks {other.name} with {self.weapon} for {damage} damage.")

        other.take_damage(damage)
        print(f"{other.name} has {other.hp} HP left.")

        heal = random.randint(0, 3)
        if heal > 0:
            self.hp += heal
            print(f"{self.name} heals for {heal} HP (now {self.hp}).")


class Villain(Character):
    def attack(self, other):
        damage = random.randint(0, len(self.weapon) * 2)

        if self.hp < 5:
            damage += 3

        if damage == 0:
            print(f"{self.name} attacks, but {other.name} dodges!")
            return

        if damage > other.hp:
            print(f"{self.name} makes a CRITICAL HIT!")
        else:
            print(f"{self.name} attacks {other.name} for {damage} damage.")

        other.take_damage(damage)
        print(f"{other.name} has {other.hp} HP left.")
