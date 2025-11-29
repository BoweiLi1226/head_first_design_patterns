# Strategy Pattern Example

from abc import ABC, abstractmethod
from typing import Protocol

class FlyBehaviour(Protocol):
    def fly(self) -> None: ...

class FlyNoWay(FlyBehaviour):
    def fly(self) -> None:
        print("I can't fly")

class FlyWithWings(FlyBehaviour):
    def fly(self) -> None:
        print("I'm flying!!")

class FlyRocketPowered(FlyBehaviour):
    def fly(self) -> None:
        print("I'm flying with a rocket!")

class QuackBehaviour(Protocol):
    def quack(self) -> None: ...

class Quack(QuackBehaviour):
    def quack(self) -> None:
        print("Quack")

class Squeak(QuackBehaviour):
    def quack(self) -> None:
        print("Squeak")

class MuteQuack(QuackBehaviour):
    def quack(self) -> None:
        print("<< Silence >>")

class Duck(ABC):
    def __init__(self):
        self.fly_behaviour: FlyBehaviour | None = None
        self.quack_behaviour: QuackBehaviour | None = None

    def perform_fly(self):
        if self.fly_behaviour:
            self.fly_behaviour.fly()

    def perform_quack(self):
        if self.quack_behaviour:
            self.quack_behaviour.quack()

    def set_fly_behaviour(self, fb: FlyBehaviour) -> None:
        self.fly_behaviour = fb

    def set_quack_behaviour(self, qb: QuackBehaviour) -> None:
        self.quack_behaviour = qb

    @abstractmethod
    def display(self) -> None: ...

    def swim(self) -> None:
        print("All ducks float, even decoys!")

class MallardDuck(Duck):
    def __init__(self):
        super().__init__()
        self.set_fly_behaviour(FlyWithWings())
        self.set_quack_behaviour(Quack())

    def display(self) -> None:
        print("I'm a real Mallard duck")

class ModelDuck(Duck):
    def __init__(self):
        super().__init__()
        self.set_fly_behaviour(FlyNoWay())
        self.set_quack_behaviour(Quack())

    def display(self) -> None:
        print("I'm a model duck")

if __name__ == '__main__':
    mallard = MallardDuck()
    mallard.display()
    mallard.swim()
    mallard.perform_fly()
    mallard.perform_quack()

    model = ModelDuck()
    model.perform_fly()
    model.set_fly_behaviour(FlyRocketPowered())
    model.perform_fly()
