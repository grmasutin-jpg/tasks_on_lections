import requests


def get_pokemon_list():
    """Выводит список первых 20 покемонов."""
    response = requests.get(
        "https://pokeapi.co/api/v2/pokemon/",
        params={"limit": 20},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    for number, pokemon in enumerate(data["results"], start=1):
        print(f"{number}. {pokemon['name']}")


def get_pokemon_info(name):
    """Выводит информацию о выбранном покемоне."""
    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon/{name}/",
        timeout=10,
    )

    if response.status_code == 404:
        print("Покемон не найден.")
        return

    response.raise_for_status()
    data = response.json()

    print(f"Имя: {data['name']}")
    print(f"Вес: {data['weight'] / 10} кг")
    print(f"Рост: {data['height'] / 10} м")

    print("Типы:")
    for item in data["types"]:
        print(item["type"]["name"])

    print("Способности:")
    for item in data["abilities"]:
        print(item["ability"]["name"])


def main():
    """Запрашивает имя покемона и выводит его характеристики."""
    try:
        get_pokemon_list()
        name = input("Имя покемона: ").strip().lower()
        get_pokemon_info(name)
    except requests.RequestException as error:
        print(f"Ошибка запроса: {error}")


if __name__ == "__main__":
    main()