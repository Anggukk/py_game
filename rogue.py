import random
from character import Character


class Rogue(Character):
    def __init__(self, name="도적", level=1):
        super().__init__(name, level, health=90, attack_power=12)

    def attack(self, target):
        target.take_damage(self.attack_power)
        print(f"기본 공격! 공격력 {self.attack_power}")

    def special_attack(self, target):
        if random.randint(1, 100) <= 70:
            target.take_damage(self.attack_power*3)
            print(f"급습! 공격력 {self.attack_power*3}")
        else:
            print("특수 공격 실패")
