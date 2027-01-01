import random
from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Laptop", 65000, 7))
manager.add_product(Product("Wireless Mouse", 1500, 25))
manager.add_product(Product("Keyboard", 3500, 15))
manager.add_product(Product("Monitor", 18000, 10))

cart = Cart()

for product in random.sample(manager.products, 3):
    cart.add_product(product)

cart.display_cart()

print(f"Total cart value: {cart.total_value()} RSD")