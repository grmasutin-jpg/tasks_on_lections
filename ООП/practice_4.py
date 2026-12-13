from random import choice


class SpaceShip:
    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel
        self.hull = 100
        self.speed = 0

    def accelerate(self, amount):
        if amount <= 0:
            return False
        if self.fuel < amount:
            print("Недостаточно топлива.")
            return False
        self.fuel -= amount
        self.speed += amount * 10
        return True

    def take_damage(self, damage):
        self.hull = max(0, self.hull - damage)

    def repair(self, amount):
        self.hull = min(100, self.hull + amount)

    def info(self):
        print(f"{self.name}: топливо {self.fuel}, корпус {self.hull}%, "
              f"скорость {self.speed} км/ч")


class CrewMember:
    def __init__(self, name, role, skill):
        self.name = name
        self.role = role
        self.skill = skill
        self.health = 100

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)


class Mission:
    def __init__(self, goal, ship, crew, repair_kits):
        self.goal = goal
        self.ship = ship
        self.crew = crew
        self.repair_kits = repair_kits

    def event(self):
        event = choice(["Астероид", "Авария", "Спокойный полёт"])
        print(f"Событие: {event}")
        if event == "Астероид":
            self.ship.take_damage(30)
        elif event == "Авария":
            self.ship.take_damage(20)
            for member in self.crew:
                member.take_damage(10)

    def repair_ship(self):
        for member in self.crew:
            if member.role == "Инженер" and member.health > 0:
                if self.repair_kits > 0 and self.ship.hull < 100:
                    self.ship.repair(member.skill)
                    self.repair_kits -= 1
                    print("Инженер отремонтировал корабль.")
                break

    def start(self):
        print(f"Цель миссии: {self.goal}")
        for step in range(3):
            print(f"Этап {step + 1}")
            if not self.ship.accelerate(10):
                print("Миссия прервана.")
                return
            self.event()
            if self.ship.hull == 0:
                print("Корабль разрушен.")
                return
            self.repair_ship()
            self.ship.info()
            for member in self.crew:
                print(f"{member.name}: здоровье {member.health}%")
        print("Миссия завершена.")


if __name__ == "__main__":
    ship = SpaceShip("Восток", 50)
    crew = [CrewMember("Алексей", "Пилот", 25),
            CrewMember("Иван", "Инженер", 30)]
    mission = Mission("Достичь орбиты Марса", ship, crew, 2)
    mission.start()
