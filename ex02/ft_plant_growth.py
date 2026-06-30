class Plant:
    def __init__(self, name: str, height: float, age: float, growth: float):
        self.name_plant = name
        self.height_plant = height
        self.age_days = age
        self.grow_older = growth

    def show(self) -> None:
        print(f"{self.name_plant}: {round(self.height_plant, 1)}cm {self.age_days} days old")

    def grow(self) -> None:
        self.height_plant += self.grow_older

    def age(self) -> None:
        self.age_days += 1


def main() -> None:
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25.0, 30, 0.8)
    inicial_height = rose.height
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    print(f"Growth this week: {round(rose.height - inicial_height, 1)}cm")


if __name__ == "__main__":
    main()
