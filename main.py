from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 65000, 7))
manager.add_product(Product("Wireless Mouse", 1500, 25))
manager.add_product(Product("Keyboard", 3500, 15))
manager.add_product(Product("Monitor", 18000, 10))