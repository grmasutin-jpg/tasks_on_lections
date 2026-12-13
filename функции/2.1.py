"""Кодировщик по шифру Цезаря."""


def caesar_coding(string, side, quality):
    """Закодировать строку шифром Цезаря.

    Args:
        string: Исходная строка.
        side: Направление сдвига: True — влево, False — вправо.
        quality: Величина сдвига (приводится к int).

    Returns:
        Зашифрованная строка в верхнем регистре.
    """
    # english: 97-122
    # russian: 1072-1103
    quality = int(quality)  # сдвиг кодировки

    string = string.lower().replace("ё", "е")

    result = ""

    for letter in string:
        letter_code = ord(letter)

        if side == True:  # кодировка влево
            if 97 <= letter_code <= 122:
                # если символ - буква из англ. алфавита
                if letter_code - quality < 97:
                    letter_code = letter_code + 26 - quality
                else:
                    letter_code -= quality

            elif 1072 <= letter_code <= 1103: 
                # если символ - буква из русского алфавита
                if letter_code - quality < 1072:
                    letter_code = letter_code + 32 - quality
                else:
                    letter_code -= quality

        else:  # кодировка вправо
            if 97 <= letter_code <= 122:
                # если символ - буква из англ. алфавита
                if letter_code + quality > 122:
                    letter_code = letter_code - 26 + quality
                else:
                    letter_code += quality

            elif 1072 <= letter_code <= 1103:
                # если символ - буква из русского алфавита
                if letter_code + quality > 1103:
                    letter_code = letter_code - 32 + quality
                else:
                    letter_code += quality

        result += chr(letter_code)

    return result.upper()


print("Введите предложение для кодировки по Цезарю:")

string = input()


print(
    "Выберите сторону кодировки (левая или правая). "
    "Для этого введите L или R в любом регистре"
)
print("кодировка по умолчанию - левая")
side = input().lower()
code_side = True

if side == "r":
    code_side = False


print("Введите степень кодировки (кол-во символов для отступа):")
quality = int(input())

result = caesar_coding(string, code_side, quality)
print("Ваше зашифрованное предложение\n" + result)