
def get_number() -> int:
    """Получение целого числа от пользователя."""
    user_input = input("Введите целое число: ")
    number = int(user_input)
    return number


def analyze_number(number: int) -> None:
    """Анализ числа с использованием условий и цикла."""

    if number > 0:
        print("Число положительное")
    elif number < 0:
        print("Число отрицательное")
    else:
        print("Число равно нулю")

    print("Числа от 1 до", abs(number))

    counter = 1
    while counter <= abs(number):
        print(counter)
        counter += 1


def main() -> None:
    """Точка входа программы."""
    number = get_number()
    analyze_number(number)


if __name__ == "__main__":
    main()
