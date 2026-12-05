class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = Plant.Statistics()
        self.set_height(height, False)
        self.set_age(age, False)

    def set_height(self, height: float, show_message: bool = True) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            if show_message:
                print("Height update rejected")
            return
        self._height = height
        if show_message:
            print(f"Height updated: {self._height}cm")

    def set_age(self, age: int, show_message: bool = True) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            if show_message:
                print("Age update rejected")
            return
        self._age = age
        if show_message:
            print(f"Age updated: {self._age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def grow(self, amount: float = 0.8) -> None:
        new_height = self._height + amount
        if new_height >= 0:
            new_height = round(new_height, 1)
        self.set_height(new_height, False)
        self._stats.add_grow()

    def age(self, days: int = 1) -> None:
        self.set_age(self._age + days, False)
        self._stats.add_age()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self._stats.add_show()

    class Statistics:
        def __init__(self) -> None:
            self._count_grow = 0
            self._count_age = 0
            self._count_show = 0

        def add_grow(self) -> None:
            self._count_grow += 1

        def add_age(self) -> None:
            self._count_age += 1

        def add_show(self) -> None:
            self._count_show += 1

        def show_stats(self) -> None:
            print(f"Stats: {self._count_grow} grow, {self._count_age} age, "
                  f"{self._count_show} show")

    def show_statistics(self) -> None:
        self._stats.show_stats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def make_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str = "unknown") -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.is_blooming:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")

    def bloom(self) -> None:
        self.is_blooming = True


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str = "unknown") -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self._seeds}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = diameter
        self._shade_calls = 0

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def show_statistics(self) -> None:
        super().show_statistics()
        print(f" {self._shade_calls} shade")

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height}cm long and {self.trunk_diameter}cm wide."
        )


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 season: str = "unknown") -> None:
        super().__init__(name, height, age)
        self.harvest_season = season
        self.nutritional_value = 0.0

    def grow(self, amount: float = 0.8) -> None:
        super().grow(amount)
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += 0.5

    def grow_and_age(self, days: int) -> None:
        for _ in range(days):
            self.grow()
            self.age()

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:g}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_statistics()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("\n=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    display_statistics(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow(8.0)
    flower.bloom()
    flower.show()
    display_statistics(flower)

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    display_statistics(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_statistics(tree)

    print("\n=== Seed")
    seed = Seed("Sunflower", 80.0, 45, "yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.grow(30.0)
    seed.age(20)
    seed.bloom()
    seed.show()
    display_statistics(seed)

    print("\n=== Anonymous")
    anonymous = Plant.make_anonymous()
    anonymous.show()
    display_statistics(anonymous)
