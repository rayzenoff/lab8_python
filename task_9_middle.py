class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Цена должна быть неотрицательным числом")

        self._price = value


def main():
    product = Product("Клавиатура", 2000)

    print(f"Товар: {product.name}")
    print(f"Начальная цена: {product.price} руб.")

    product.price = 2500
    print(f"Новая цена: {product.price} руб.")

    try:
        product.price = -100
    except ValueError as error:
        print(f"Ошибка: {error}")

    print(f"Итоговая цена: {product.price} руб.")


if __name__ == "__main__":
    main()