import random
from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Laptop", 65000, 5))
manager.add_product(Product("Mouse", 1500, 20))
manager.add_product(Product("Keyboard", 3500, 10))
manager.add_product(Product("Monitor", 18000, 8))

cart = Cart()

for product in random.sample(manager.products, 3):
    cart.add_product(product)

print("Shopping cart:")
cart.display_cart()

print(f"Total cart value: {cart.total_value()} RSD")