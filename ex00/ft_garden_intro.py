class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


def ft_garden_intro(plant: Plant) -> None:
    print(f"Plant: {plant.name}")
    print(f"Height: {plant.height}cm")
    print(f"Age: {plant.age} days")


def main() -> None:
    rose = Plant("rose", 25, 30)
    
    print("=== Welcome to My Garden ===")
    ft_garden_intro(rose)
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    main()