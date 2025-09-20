class Product:
    inventory = []  # Class variable to store all product instances
    product_counter = 0  # To auto-generate unique product IDs

    def __init__(self, product_id, name, category, quantity, price, supplier):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price
        self.supplier = supplier

    @classmethod
    def add_product(cls, name, category, quantity, price, supplier):
        cls.product_counter += 1
        new_product = Product(cls.product_counter, name, category, quantity, price, supplier)
        cls.inventory.append(new_product)
        return "Product added successfully"

# -----------------------------
# Example Test Cases (Try These)
# -----------------------------

# Add a product
p1 = Product.add_product("PC", "Electronics", 50, 1000, "Supplier A")
print(p1)  # Output: Product added successfully
