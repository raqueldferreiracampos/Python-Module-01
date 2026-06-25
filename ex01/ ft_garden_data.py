class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age
        return

    def display(self) -> None:
        print(f"{self.name}: {self.height}cm {self.age} days old")

def ft_garden_data(plants) -> None:
    print("=== Garden Plant Registry ===")
    for plant in plants:
        plant.display