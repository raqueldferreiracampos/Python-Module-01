class Plants:
    def __init__(self, name: str, height: float, age: int, growth: float):
        self._name = name
        self._height = height
        self._age = age
        self._grow = growth

    def grow(self) -> None:
        self._height += self._growth

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"Created: {self._name}: {round(self._height, 1)}cm, {self._age} days old")


def main() -> None:
    print("=== Plant Factory Output ===")
    plants = [
        Plants("Rose", 25, 30, 0),
        Plants("Oak", 200, 365, 0),
        Plants("Cactus", 5.0, 90, 0),
        Plants("Sunflower", 80, 45, 0),
        Plants("Fern", 15, 120, 0)
    ]

    for plant in plants:
        plant.show()


if __name__ == "__main__":
    main()
