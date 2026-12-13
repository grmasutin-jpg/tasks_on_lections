
class Product:
    def __init__(self, name, price, stock, category):
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        """Добавляет товар в корзину."""
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным.")
        self.update_quantity(product, self.items.get(product, 0) + quantity)

    def remove_product(self, product):
        if product in self.items:
            del self.items[product]

    def update_quantity(self, product, quantity):
        if quantity < 0 or quantity > product.stock:
            raise ValueError("Недопустимое количество товара.")
        if quantity == 0:
            self.remove_product(product)
        else:
            self.items[product] = quantity


class Order:
    def __init__(self, cart, discount=0, tax=0):
        if not cart.items:
            raise ValueError("Корзина пуста.")
        if not 0 <= discount <= 100 or tax < 0:
            raise ValueError("Некорректная скидка или налог.")
        self.items = cart.items.copy()
        self.discount = discount
        self.tax = tax
        self.paid = False
        self.total = self.calculate_total()

    def calculate_total(self):
        total = 0
        for product, quantity in self.items.items():
            total += product.price * quantity
        total -= total * self.discount / 100
        total += total * self.tax / 100
        return round(total, 2)

    def purchase(self):
        """Проверяет остатки и списывает купленные товары."""
        if self.paid:
            raise ValueError("Заказ уже оформлен.")
        for product, quantity in self.items.items():
            if quantity > product.stock:
                raise ValueError(f"Недостаточно товара: {product.name}")
        for product, quantity in self.items.items():
            product.stock -= quantity
        self.paid = True


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.orders = []
        self.cart = ShoppingCart()

    def checkout(self, discount=0, tax=0):
        order = Order(self.cart, discount, tax)
        order.purchase()
        self.orders.append(order)
        self.cart.items.clear()
        return order

    def show_history(self):
        for order in self.orders:
            print(f"Заказ на сумму {order.total:.2f} руб.")


if __name__ == "__main__":
    phone = Product("Телефон", 20000, 5, "Электроника")
    case = Product("Чехол", 1000, 10, "Аксессуары")
    customer = Customer("Максим", "max@example.com")
    customer.cart.add_product(phone)
    customer.cart.add_product(case, 2)
    customer.cart.update_quantity(case, 1)
    customer.cart.remove_product(case)
    customer.cart.add_product(case)
    order = customer.checkout(discount=10, tax=20)
    customer.show_history()
    print(f"Телефонов на складе: {phone.stock}")
