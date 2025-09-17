class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin
        self.__secret_identity = f"{name} from {origin}"  # Encapsulated attribute

    def reveal_identity(self):
        return f"My secret identity is {self.__secret_identity}"

    def use_power(self):
        return f"{self.name} uses {self.power}!"

# Subclass with polymorphism
class FlyingSuperhero(Superhero):
    def use_power(self):
        return f"{self.name} takes off into the sky with {self.power} ✈️!"

# Another subclass
class Speedster(Superhero):
    def use_power(self):
        return f"{self.name} blurs past you with {self.power} ⚡!"

# Example usage
hero1 = FlyingSuperhero("Skyhawk", "Flight", "Cloud City")
hero2 = Speedster("Dash", "Super Speed", "Metroville")

print(hero1.use_power())
print(hero2.use_power())
print(hero1.reveal_identity())

Activity 2

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        return f"{self.brand} is Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return f"{self.brand} is Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return f"{self.brand} is Sailing 🚤"

# Example usage
vehicles = [
    Car("Toyota"),
    Plane("Boeing"),
    Boat("Yamaha")
]

for v in vehicles:
    print(v.move())