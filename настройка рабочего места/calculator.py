
"""Калькулятор для выполнения основных математических операций."""


def add_numbers(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Возвращает результат деления двух чисел.

    Raises:
        ValueError: Если делитель равен нулю.
    """
    if b == 0:
        raise ValueError("Деление на ноль невозможно.")

    return a / b


def power(a: float, b: float) -> float:
    """Возвращает результат возведения числа a в степень b."""
    return a ** b


def calculate(expression: str) -> float:
    """Разбирает выражение и выполняет математическую операцию.

    Args:
        expression (str): Математическое выражение.

    Returns:
        float: Результат вычисления.

    Raises:
        ValueError: Если выражение или операция некорректны.
    """
    parts = expression.split()

    if len(parts) != 3:
        raise ValueError("Введите выражение в формате: число операция число.")

    a, operator, b = parts
    a = float(a)
    b = float(b)

    match operator:
        case "+":
            return add_numbers(a, b)
        case "-":
            return subtract(a, b)
        case "*":
            return multiply(a, b)
        case "/":
            return divide(a, b)
        case "^" | "**":
            return power(a, b)
        case _:
            raise ValueError("Неизвестная математическая операция.")


def main():
    """Запрашивает выражение, вычисляет и выводит результат.

    При возникновении ошибки повторяет запрос выражения.
    """
    while True:
        expression = input("Введите выражение: ").strip()

        try:
            solution = calculate(expression)
        except (ValueError, ArithmeticError) as error:
            print(f"Ошибка при вычислении: {error}")
            print("Используйте операции +, -, *, /, ^, **.")
            print("Вводите выражение через пробел.")
            continue

        break

    print(f"Решение: {solution}")


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
