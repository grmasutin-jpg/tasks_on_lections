
class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def description(self):
        return f"{self.name}, скорость: {self.speed} км/ч"


class Car(Vehicle):
    def description(self):
        return f"Автомобиль: {super().description()}"


class Bicycle(Vehicle):
    def description(self):
        return f"Велосипед: {super().description()}"


class Plane(Vehicle):
    def description(self):
        return f"Самолёт: {super().description()}"


if __name__ == "__main__":
    vehicles = [Car("Toyota", 180), Bicycle("Stels", 30),
                Plane("Boeing", 900)]
    for vehicle in vehicles:
        print(vehicle.description())
