class Plant:
    def __init__(self, name: str, height: float, age: int, growth: float):
        self._name = name
        self._grow = growth

        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0
        else:
            self._height = height

        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age
        print(f"Plant created: {self._name}: {round(self.get_height(), 1)}cm, {self.get_age()} days old")

    def grow(self) -> None:
        self._height += self._grow

    def age(self) -> None:
        self._age += 1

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
        print(f"Current state: {self._name}: {round(self.get_height(), 1)}cm, {self.get_age()} days old")


def main() -> None:
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 15.0, 10, 0.8)
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-25.0)
    rose.set_age(-30)
    print()
    rose.show()

if __name__ == "__main__":
    main()
