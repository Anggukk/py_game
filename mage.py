from character import Character


class Mage(Character):
    def __init__(self, name="마법사", level=1, mana=100):
        super().__init__(name, level, health=80, attack_power=18)
        self.mana = mana

    def attack(self, target):

        print(f"{self.name}의 기본 공격! 공격력 {self.attack_power}")
        target.take_damage(self.attack_power, self.name)

    def special_attack(self, target):
        if self.mana >= 20:
            self.mana -= 20
            print(f"""파이어볼! 공격력 {self.attack_power*1.5}
        마나가 20 감소합니다. 현재 마나 : {self.mana}""")
            target.take_damage(int(self.attack_power*1.5), self.name)
        else:
            print(f"마나 부족으로 공격 실패 .. 현재 마나 : {self.mana}")
