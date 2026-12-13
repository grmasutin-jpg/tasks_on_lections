"""Генератор паролей с заданным количеством символов."""

from random import randint
from secrets import SystemRandom


def generate_password(
    length: int,
    upper_amount: int,
    digits_amount: int,
    special_amount: int,
) -> str:
    """Генерирует случайный пароль с заданными параметрами.

    Args:
        length (int): Длина пароля.
        upper_amount (int): Количество заглавных букв.
        digits_amount (int): Количество цифр.
        special_amount (int): Количество специальных символов.

    Returns:
        str: Сгенерированный пароль.
    """
    lower_amount = length - upper_amount - digits_amount - special_amount

    lower_register = "abcdefghijklmnopqrstuvwxyz"
    upper_register = lower_register.upper()
    digits = "0123456789"
    special_symbols = "!@#$%;*/&?()[]{}-_+="

    pre_password = []

    for _ in range(lower_amount):
        symbol_index = randint(0, len(lower_register) - 1)
        pre_password.append(lower_register[symbol_index])

    for _ in range(upper_amount):
        symbol_index = randint(0, len(upper_register) - 1)
        pre_password.append(upper_register[symbol_index])

    for _ in range(digits_amount):
        symbol_index = randint(0, len(digits) - 1)
        pre_password.append(digits[symbol_index])

    for _ in range(special_amount):
        symbol_index = randint(0, len(special_symbols) - 1)
        pre_password.append(special_symbols[symbol_index])

    SystemRandom().shuffle(pre_password)
    password = "".join(pre_password)

    return password


def main():
    """Запрашивает параметры пароля и выводит результат."""
    print("Вас приветствует генератор паролей.")

    length = int(input("Введите длину пароля: "))
    upper_amount = int(input("Введите количество заглавных букв: "))
    digits_amount = int(input("Введите количество цифр: "))
    special_amount = int(input("Введите количество спецсимволов: "))

    password = generate_password(
        length, upper_amount, digits_amount, special_amount
    )

    print(f"Готовый пароль:\n{password}")


if __name__ == "__main__":
    main()