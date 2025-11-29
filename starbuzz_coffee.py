# Decorator pattern Example

from abc import ABC, abstractmethod
from enum import Enum

class Size(Enum):
    TALL = 1
    GRANDE = 2
    VENTI = 3

# Base (abstract) beverage type
class Beverage(ABC):
    def __init__(self):
        self.description: str = "Unknown Beverage"
        self.size: Size = Size.TALL

    def get_description(self) -> str:
        return self.description

    def set_size(self, size: Size) -> None:
        self.size = size

    def get_size(self) -> Size:
        return self.size

    @abstractmethod
    def cost(self) -> float: ...
    
# Concrete beverage types
class HouseBlend(Beverage):
    def __init__(self):
        super().__init__()
        self.description = "HouseBlend"

    def cost(self) -> float:
        return .89

class DarkRoast(Beverage):
    def __init__(self):
        super().__init__()
        self.description = "DarkRoast"

    def cost(self) -> float:
        return .99

class Decaf(Beverage):
    def __init__(self):
        super().__init__()
        self.description = "Decaf"

    def cost(self) -> float:
        return 1.05

class Espresso(Beverage):
    def __init__(self):
        super().__init__()
        self.description = "Espresso"

    def cost(self) -> float:
        return 1.99

# Decorators
class CondimentDecorator(Beverage):
    def __init__(self, beverage: Beverage):
        self.beverage: Beverage = beverage

    def get_size(self) -> Size:
        return self.beverage.get_size()

    @abstractmethod
    def cost(self) -> float: ...

    @abstractmethod
    def get_description(self) -> str: ...

class Milk(CondimentDecorator):
    def __init__(self, beverage: Beverage):
        super().__init__(beverage)

    def cost(self) -> float:
        return .10 + self.beverage.cost()

    def get_description(self) -> str:
        return self.beverage.get_description() + ", Milk"

class Mocha(CondimentDecorator):
    def __init__(self, beverage: Beverage):
        super().__init__(beverage)

    def cost(self) -> float:
        return .20 + self.beverage.cost()

    def get_description(self) -> str:
        return self.beverage.get_description() + ", Mocha"

class Soy(CondimentDecorator):
    def __init__(self, beverage: Beverage):
        super().__init__(beverage)

    def cost(self) -> float:
        cost: float = self.beverage.cost()
        if self.get_size() is Size.TALL:
            cost += 0.10
        elif self.get_size() is Size.GRANDE:
            cost += 0.15
        elif self.get_size() is Size.VENTI:
            cost += 0.20
        return cost

    def get_description(self) -> str:
        return self.beverage.get_description() + ", Soy"

class Whip(CondimentDecorator):
    def __init__(self, beverage: Beverage):
        super().__init__(beverage)

    def cost(self) -> float:
        return .10 + self.beverage.cost()

    def get_description(self) -> str:
        return self.beverage.get_description() + ", Whip"

if __name__ == '__main__':
    dark_roast: Beverage = DarkRoast()
    dark_roast_with_mocha: Beverage = Mocha(dark_roast)
    dark_roast_with_mocha_and_whip: Beverage = Whip(dark_roast_with_mocha)
    print(dark_roast_with_mocha_and_whip.get_description())
    print(f"{dark_roast_with_mocha_and_whip.cost():.2f}")
    
    double_mocha_soy_latte_with_whip = Whip(Soy(Mocha(Mocha(HouseBlend()))))
    print(double_mocha_soy_latte_with_whip.get_description())
    print(f"{double_mocha_soy_latte_with_whip.cost():.2f}")
