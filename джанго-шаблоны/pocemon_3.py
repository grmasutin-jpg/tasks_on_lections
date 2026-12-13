import requests


class Pokemon:
    """Хранит характеристики покемона."""

    def __init__(self, name):
        response = requests.get(
            f"https://pokeapi.co/api/v2/pokemon/{name}/",
            timeout=10,
        )

        if response.status_code == 404:
            raise ValueError("Покемон не найден.")

        response.raise_for_status()
        data = response.json()

        self.name = data["name"]
        self.height = data["height"] / 10
        self.weight = data["weight"] / 10

        self.types = []
        self.abilities = []

        for item in data["types"]:
            self.types.append(item["type"]["name"])

        for item in data["abilities"]:
            self.abilities.append(item["ability"]["name"])

        for item in data["stats"]:
            stat_name = item["stat"]["name"]

            if stat_name == "hp":
                self.hp = item["base_stat"]
            elif stat_name == "attack":
                self.attack = item["base_stat"]
            elif stat_name == "defense":
                self.defense = item["base_stat"]

    def info(self):
        """Выводит информацию о покемоне."""
        print(f"Имя: {self.name}")
        print(f"Рост: {self.height} м")
        print(f"Вес: {self.weight} кг")
        print(f"Здоровье: {self.hp}")
        print(f"Атака: {self.attack}")
        print(f"Защита: {self.defense}")
        print(f"Типы: {', '.join(self.types)}")
        print(f"Способности: {', '.join(self.abilities)}")


class PokemonTeam:
    """Управляет командой покемонов."""

    def __init__(self):
        self.pokemons = []

    def find_pokemon(self, name):
        """Ищет покемона по имени."""
        for pokemon in self.pokemons:
            if pokemon.name == name:
                return pokemon

        return None

    def add_pokemon(self, name):
        """Добавляет покемона в команду."""
        if self.find_pokemon(name) is not None:
            print("Этот покемон уже есть в команде.")
            return

        pokemon = Pokemon(name)
        self.pokemons.append(pokemon)

        print(f"Покемон {name} добавлен.")

    def remove_pokemon(self, name):
        """Удаляет покемона из команды."""
        pokemon = self.find_pokemon(name)

        if pokemon is None:
            print("Покемон не найден в команде.")
            return

        self.pokemons.remove(pokemon)
        print(f"Покемон {name} удалён.")

    def show_team(self):
        """Выводит информацию обо всей команде."""
        if not self.pokemons:
            print("Команда пуста.")
            return

        for pokemon in self.pokemons:
            pokemon.info()
            print("--------------------")

    def battle(self, first_name, second_name):
        """Проводит тренировочный бой."""
        first = self.find_pokemon(first_name)
        second = self.find_pokemon(second_name)

        if first is None or second is None:
            print("Один из покемонов отсутствует в команде.")
            return

        if first is second:
            print("Покемон не может сражаться сам с собой.")
            return

        first_hp = first.hp
        second_hp = second.hp

        first_damage = max(1, first.attack - second.defense // 2)
        second_damage = max(1, second.attack - first.defense // 2)

        while first_hp > 0 and second_hp > 0:
            second_hp -= first_damage

            if second_hp <= 0:
                break

            first_hp -= second_damage

        if first_hp > 0:
            print(f"Победитель: {first.name}")
        else:
            print(f"Победитель: {second.name}")

def main():
    """Запускает менеджер команды покемонов."""
    team = PokemonTeam()

    while True:
        print("\n1. Добавить покемона")
        print("2. Удалить покемона")
        print("3. Показать команду")
        print("4. Найти покемона")
        print("5. Провести тренировочный бой")
        print("0. Завершить программу")

        action = input("Выберите действие: ")

        try:
            match action:
                case "1":
                    name = input("Имя: ").strip().lower()
                    team.add_pokemon(name)

                case "2":
                    name = input("Имя: ").strip().lower()
                    team.remove_pokemon(name)

                case "3":
                    team.show_team()

                case "4":
                    name = input("Имя: ").strip().lower()
                    pokemon = team.find_pokemon(name)

                    if pokemon is not None:
                        pokemon.info()
                    else:
                        print("Покемон не найден.")

                case "5":
                    first = input("Первый покемон: ").strip().lower()
                    second = input("Второй покемон: ").strip().lower()
                    team.battle(first, second)

                case "0":
                    break

                case _:
                    print("Неизвестное действие.")

        except (ValueError, requests.RequestException) as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()