def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True


def main():
    numbers = [1, 2, 4, 7, 9, 13]

    for number in numbers:
        if is_prime(number):
            print(f"{number} — простое число")
        else:
            print(f"{number} — не простое число")


if __name__ == "__main__":
    main()