from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 65000, 5))
manager.add_product(Product("Mouse", 1500, 20))
manager.add_product(Product("Keyboard", 3500, 10))
manager.add_product(Product("Monitor", 18000, 8))

print("Available products:")
manager.display_products()

print(f"Total inventory value: {manager.total_inventory_value()} RSD")