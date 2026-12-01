import logging


def calculate_average(numbers):
    logging.info("Начало вычисления среднего значения")

    if not numbers:
        logging.error("Список чисел пуст")
        return None

    if len(numbers) < 3:
        logging.warning("Для анализа передано мало чисел")

    result = sum(numbers) / len(numbers)
    logging.info("Среднее значение: %.2f", result)

    return result


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    calculate_average([10, 20, 30])
    calculate_average([50])
    calculate_average([])


if __name__ == "__main__":
    main()