from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name, level, health, attack_power):
        self.name = name
        self.level = level
        self.health = health
        self.dhealth = health
        self.attack_power = attack_power

    @abstractmethod
    def attack(self, target):
        # 기본 공격(추상 메서드)
        pass

    @abstractmethod
    def special_attack(self, target):
        # 특수공격(추상 메서드)
        pass

    def take_damage(self, damage, attacker_name=None):
        # 피해를 입으면 체력이 감소
        self.health -= damage

        if self.health <= 0:
            self.health = 0

        print(f"""{self.name}가 {attacker_name}에게 피해를 입었습니다. 체력 감소!! 체력 : {self.health}
    ================================================
        """)

    def is_alive(self):
        # 체력이 0 이하이면 false 반환
        return self.health > 0

    def show_status(self):
        # 캐릭터 정보를 출력
        print(
            f"이름 : {self.name} | 레벨 : {self.level} | 체력 : {self.health} | 공격력 : {self.attack_power}")

    def reset_health(self):
        # 캐릭터의 체력을 초기화
        self.health = self.dhealth

    def get_name(self):
        # 캐릭터의 이름을 가져옴
        return self.name
