import random
import time


class BattleManager:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy

    def start_battle(self):
        print("전투 시작!")
        time.sleep(1)

        first, second = (self.player, self.enemy) if random.choice(
            [True, False]) else (self.enemy, self.player)

        print(f"{first.get_name()}가 먼저 공격합니다.\n")
        time.sleep(1)

        while self.player.is_alive() and self.enemy.is_alive():
            self.take_turn(first, second)
            if not second.is_alive():
                print(f"{second.get_name()}가 쓰러졌습니다! 전투 종료!")
                break

            self.take_turn(second, first)
            if not first.is_alive():
                print(f"{first.get_name()}가 쓰러졌습니다! 전투 종료!")
                break

            return self.player if self.player.is_alive() else self.enemy
            time.sleep(1)

        winner = self.player if self.player.is_alive() else self.enemy
        return winner

    def take_turn(self, attacker, defender):
        action_roll = random.randint(1, 100)
        try:
            if action_roll <= 70:
                attacker.attack(defender)
            else:
                attacker.special_attack(defender)
        except AttributeError as e:
            print(f"{attacker.get_name()}의 공격 실패 : {e}")
