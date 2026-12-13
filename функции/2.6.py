"""Игра "Виселица" (Hangman)."""


def print_hanged_man(attempt: int) -> None:
    """Вывести текущее изображение виселицы.

    Args:
        attempt: Количество уже совершённых ошибок (0-6).
    """
    #     +---+\n
    #     |   |\n
    #     O   |\n
    #    /|\  |\n
    #    / \  |\n
    #         |\n
    # =========\n
    match attempt:
        case 0:
            print(
                "      +---+\n",
                "     |   |\n",
                "         |\n",
                "         |" + "\n",
                "         |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 1:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"         |" + "\n",
                r"         |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 2:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"     |   |" + "\n",
                r"         |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 3:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"    /|   |" + "\n",
                r"         |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 4:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"    /|\  |" + "\n",
                r"         |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 5:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"    /|\  |" + "\n",
                r"    /    |" + "\n",
                "         |\n",
                " =========\n",
            )
        case 6:
            print(
                "      +---+\n",
                "     |   |\n",
                "     O   |\n",
                r"    /|\  |" + "\n",
                r"    / \  |" + "\n",
                "         |\n",
                " =========\n",
            )


def guess_word(field: str, secret_word: str, letter: str) -> str:
    """Открыть в поле все вхождения угаданной буквы.

    Args:
        field: Текущее состояние угадываемого слова (прочерки и буквы).
        secret_word: Загаданное слово.
        letter: Буква, которую ввёл игрок.

    Returns:
        Новое состояние поля, в котором угаданная буква открыта
        на всех соответствующих позициях.
    """
    new_field = list(field)

    for i in range(len(secret_word)):
        if secret_word[i] == letter:
            new_field[i] = letter

    return "".join(new_field)


def play_game(field: str, secret_word: str) -> None:
    """Провести один раунд игры.

    Args:
        field: Начальное состояние поля (обычно прочерки).
        secret_word: Загаданное слово.
    """
    attempt = 0
    banned_letters = []
    game_over = True

    while attempt != 6:
        print_hanged_man(attempt)
        if banned_letters != []:
            print("Ранее использованные неподходящие буквы:")
            print(", ".join(banned_letters))
        print(f"Ваше слово на данный момент: {field}")

        print("Введите предполагаемую букву")
        letter = input().lower()

        new_field = guess_word(field, secret_word, letter)
        if field == new_field:
            attempt += 1
            banned_letters.append(letter)
        else:
            field = new_field

        if field == secret_word:
            game_over = False
            break

    if game_over:
        print(f"Игра окончена! Загаданное слово: {secret_word}")
        print_hanged_man(attempt)
    else:
        print("Вы выиграли!")
        print_hanged_man(attempt)
        print(field)


def start_game() -> None:
    """Запустить игру "Виселица"."""
    print(
        "========================================"
        "========================================"
    )
    print(
        'Игра "Виселица". Угадайте загаданное слово по буквам, '
        "пока человечка не повесили"
    )

    secret_word = "word"
    field = "_" * len(secret_word)

    play_game(field, secret_word)


start_game()