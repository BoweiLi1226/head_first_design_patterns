# Strategy Pattern Design Puzzle

from abc import ABC
from typing import Protocol

class WeaponBehaviour(Protocol):
    def use_weapon(self) -> None: ...

class BowAndArrowBehaviour(WeaponBehaviour):
    def use_weapon(self) -> None:
        print("Bow and Arrow")

class AxeBehaviour(WeaponBehaviour):
    def use_weapon(self) -> None:
        print("Axe")

class SwordBehaviour(WeaponBehaviour):
    def use_weapon(self) -> None:
        print("Sword")

class KnifeBehaviour(WeaponBehaviour):
    def use_weapon(self) -> None:
        print("Knife")

class Character(ABC):
    def __init__(self):
        self.weapon_behaviour: WeaponBehaviour | None = None

    def set_weapon(self, w: WeaponBehaviour) -> None:
        self.weapon_behaviour = w

    def fight(self) -> None:
        if self.weapon_behaviour:
            self.weapon_behaviour.use_weapon()

class King(Character):
    def __init__(self):
        super().__init__()
        self.set_weapon(AxeBehaviour())

class Queen(Character):
    def __init__(self):
        super().__init__()
        self.set_weapon(BowAndArrowBehaviour())

class Knight(Character):
    def __init__(self):
        super().__init__()
        self.set_weapon(SwordBehaviour())

class Troll(Character):
    def __init__(self):
        super().__init__()
        self.set_weapon(KnifeBehaviour())

if __name__ == '__main__':
    knight = Knight()
    knight.fight()
    knight.set_weapon(BowAndArrowBehaviour())
    knight.fight()
