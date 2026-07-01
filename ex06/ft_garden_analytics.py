class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(self, name: str, height: float,
                 age: int, growth: float) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._growth = growth
        self._stats = self.Stats()

    @staticmethod
    def age_checker(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def grow(self) -> None:
        self._height += self._growth
        self._stats.record_grow()

    def age(self) -> None:
        self._age += 1
        self._stats.record_age()

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(self._height, 1)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {round(self._age, 1)} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_name(self) -> str:
        return self._name

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self._name}: {round(self.get_height(), 1)}cm, "
              f"{self.get_age()} days old")

    def show_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._color = color
        self._bloom = False

    def bloom(self) -> None:
        print(f"[asking the {self._name} to bloom]")
        self._bloom = True

    def get_color(self) -> str:
        return self._color

    def get_bloom(self) -> bool:
        return self._bloom

    def show(self) -> None:
        super().show()
        print(f" Color: {self.get_color()}")
        if self.get_bloom():
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 seed_yield: int, growth: float) -> None:
        super().__init__(name, height, age, color, growth)
        self._seed_yield = seed_yield
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._seed_yield

    def get_seeds(self) -> int:
        return self._seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.get_seeds()}")


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f" {self._shade_calls} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree.TreeStats = Tree.TreeStats()

    def get_trunk_diameter(self) -> float:
        return self._trunk_diameter

    def produce_shade(self) -> None:
        self._stats.record_shade()
        print(f"[asking the {self._name} to produce shade]")
        print(f"Tree {self._name} now produces a shade of "
              f"{self._height} long and {self._trunk_diameter} wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.get_trunk_diameter()}cm")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.show_stats()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.age_checker(30)}")
    print(f"Is 400 days more than a year? -> {Plant.age_checker(400)}")
    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", 8.0)
    rose.show()
    display_stats(rose)
    rose.grow()
    rose.bloom()
    rose.show()
    display_stats(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0, 2.0)
    oak.show()
    display_stats(oak)
    oak.produce_shade()
    display_stats(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 42, 30.0)
    sunflower.show()
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print()

    print("=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    display_stats(unknown)


if __name__ == "__main__":
    main()
