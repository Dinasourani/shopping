# Simple Shopping Cart System (OOP Project)

class Product:
    def init(self, name, price):
        self.name = name
        self.price = price

    def str(self):
        return f"{self.name} - {self.price}"


class Cart:
    def init(self):
        self.products = []

    def add(self, product):
        self.products.append(product)

    def total_price(self):
        return sum(p.price for p in self.products)

    def str(self):
        if not self.products:
            return "Cart is empty!"

        result = "🛒 Products in Cart:\n\n"

        for p in self.products:
            result += f"- {p.name}: {p.price}\n"

        result += f"\n💰 Total Price: {self.total_price()}"
        return result


# ---------------- MAIN PROGRAM ----------------

cart = Cart()

while True:
    name = input("Enter product name (or type 'stop'): ")

    if name.lower() == "stop":
        break

    price = int(input("Enter product price: "))

    product = Product(name, price)
    cart.add(product)

print("\n" + str(cart))