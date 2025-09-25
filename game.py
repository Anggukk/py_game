from warrior import Warrior
from mage import Mage
from rogue import Rogue
from battle_manager import BattleManager


def choose_character(prompt):
    character_dict = {
        "1": Warrior,
        "2": Mage,
        "3": Rogue
    }

    while True:
        print(prompt)
        print("1. 전사 2. 마법사 3. 도적")
        choice = input("선택 : ")
        if choice in character_dict:
            return character_dict[choice]()

        else:
            print("잘못된 입력입니다. 다시 선택해주세요.\n")


def main_game():
    print("==== RPG 게임 시작 ====\n")
    player = choose_character("당신의 캐릭터를 선택하세요 : ")

    while True:
        enemy = choose_character("상대 캐릭터를 선택하세요 : ")
        battle = BattleManager(player, enemy)
        battle.start_battle()

        winner = battle.start_battle()

        if winner == player:
            again = input("승리했습니다.! 새로운 적과 전투를 진행하시겠습니까? (y/n) : ")
            if again != "y":
                print("게임을 종료합니다. 수고하셨습니다!")
                break
            player.reset_health()
        else:
            print("패배했습니다.. 게임 종료!")
            break


if __name__ == "__main__":
    main_game()
