class Customer:
    def __init__(self,name):
        self.name = name 
        self.cart = []
    def add_to_cart(self, product):
        self.cart.append(product)
        print(f"{product.name} added to cart")
    def remove_from_cart(self, product):
        if product in self.cart:
            self.cart.remove(product)
            print(f"{product.name} removed from cart")
    def checkout(self):
        total = 0
        for product in self.cart:
            total += product.apply_discount()
        print(f"Total price after discount: {total}")
        return total