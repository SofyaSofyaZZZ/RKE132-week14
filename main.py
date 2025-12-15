from file_utils import get_random_from_file
from characters import Hero, Villain

hero_name = get_random_from_file("data/heroes.txt")
villain_name = get_random_from_file("data/villains.txt")
weapon = get_random_from_file("data/weapons.txt")

hero = Hero(hero_name, weapon)
villain = Villain(villain_name, weapon)

print("=== BATTLE BEGINS ===")
print(f"Hero: {hero.name} | HP: {hero.hp} | Weapon: {hero.weapon}")
print(f"Villain: {villain.name} | HP: {villain.hp} | Weapon: {villain.weapon}")
print()

round_number = 1

while hero.is_alive() and villain.is_alive():
    print(f"--- ROUND {round_number} ---")

    hero.attack(villain)
    if not villain.is_alive():
        break

    villain.attack(hero)
    round_number += 1
    print()

print("=== BATTLE ENDS ===")

if hero.is_alive():
    print("Hero saves the day.")
else:
    print("Dark Side wins.")
