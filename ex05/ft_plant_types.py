class Plant:
    def __init__(self, name: str, height: float, age: int, growth: float):
        self._name = name
        self._growth = growth
        self._height = height
        self._age = age

    def age(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height += self._growth

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print(f"Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(self._height, 1)}cm")

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print(f"Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {round(self._age, 1)} days")

    def get_height(self) -> float:
        return self._height
    
    def get_age(self) -> int:
        return self._age
    
    def show(self) -> None:
        print(f"{self._name}: {round(self.get_height(), 1)}cm, {self.get_age()} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._color = color
        self._bloom: bool = False

    def bloom(self) -> None:
        print(f"[asking the {self._name} to bloom]")
        self._bloom = True

    def get_color(self) -> str:
        return self._color

    def get_bloom(self) -> bool:
        return self._bloom

    def show(self) -> None:
        super().show()
        print(f"Color: {self.get_color()}")
        if self.get_bloom():
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_diameter: float, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._trunk_diameter = trunk_diameter

    def get_trunk_diameter(self) -> float:
     return self._trunk_diameter

    def produce_shade(self) -> None:
        print(f"[asking the {self._name} to produce shade]")
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height} long and"
              f"{self._trunk_diameter} wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.get_trunk_diameter()}cm")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str, growth: float, nutritional_value: int) -> None:
        super().__init__(name, height, age, growth)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_harvest_season(self) -> str:
        return self.harvest_season
    
    def get_nutritional_value(self) -> int:
        return self.nutritional_value
    
    def get_grow_age(self, days: int) -> None:
        for day in range(0, days):
            super().age()
            super().grow()
            self.nutritional_value += 1
        print(f"[make {self._name} grow and age for {days} days]")

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.get_harvest_season()}")
        print(f"Nutritional value: {self.get_nutritional_value()}")


def main() -> None:
    print("=== Garden Security System ===")
    print("=== Flower")
    flower = Flower("rose", 15.0, 10, "red", 0)
    flower.show()
    flower.bloom()
    flower.show()

    print()

    print("=== Tree")
    tree = Tree("Oak", 200, 365, 5, 0)
    tree.show()

    print()

    print("=== Vegetable")
    vegetable = Vegetable("tomato", 5.0, 10, "april", 0, 0)
    vegetable.show()
    vegetable.get_grow_age(20)
    vegetable.show()
    
if __name__ == "__main__":
    main()
