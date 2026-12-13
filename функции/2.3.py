"""Расчёт фасовки пирожных в коробки по 3 и по 5 штук."""


def print_pack_report(number):
    """Вывести отчёт о фасовке пирожных для чисел от number до 1.

    Для каждого числа в порядке убывания выводится строка с рекомендацией:
    «расфасуем по 3 или по 5», «расфасуем по 5», «расфасуем по 3»
    или «не заказываем!».

    Args:
        number: Целое положительное число больше единицы —
            верхняя граница перебора.
    """
    for amount_of_cakes in range(number, 0, -1):
        if amount_of_cakes % 5 == 0 and amount_of_cakes % 3 == 0:
            print(f"{amount_of_cakes} - расфасуем по 3 или по 5")

        elif amount_of_cakes % 5 == 0:
            print(f"{amount_of_cakes} - расфасуем по 5")

        elif amount_of_cakes % 3 == 0:
            print(f"{amount_of_cakes} - расфасуем по 3")

        else:
            print(f"{amount_of_cakes} - не заказываем!")


print("Введите целое число для расчета фасовки пирожных")
number = int(input())

print_pack_report(number)