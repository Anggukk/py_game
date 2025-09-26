from character import Character


class Warrior(Character):
    def __init__(self, name="전사", level=1):
        super().__init__(name, level, health=100, attack_power=15)

    def attack(self, target):

        print(f"{self.name}의 기본 공격! 공격력 {self.attack_power}")
        target.take_damage(self.attack_power, self.name)

    def special_attack(self, target):
        self.health -= 5
        print(f"""강력한 일격! 공격력 {self.attack_power*2}
    체력이 5 감소합니다. 현재 체력 : {self.health}
        """)
        target.take_damage(self.attack_power*2, self.name)
