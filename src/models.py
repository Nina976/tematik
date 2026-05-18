class Product:
    def __init__(self, name, id, price):
        self.name = name
        self.id = id
        self.price = price
    def display_info(self):
        print(f"Name: {self.name}, ID: {self.id}, Price: {self.price}")
    def apply_discount(self):
        pass 

class Electronics(Product):
    def apply_discount(self):
        return self.price * 0.9

class Clothing(Product):
    def apply_discount(self):
        return self.price * 0.8