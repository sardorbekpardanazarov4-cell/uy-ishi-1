class Pizza:
    order_count = 0   # Klass o‘zgaruvchisi

    def __init__(self, ingredients):
        Pizza.order_count += 1
        self.order_number = Pizza.order_count
        self.ingredients = ingredients

    # --- Klass metodlari ---
    @classmethod
    def hawaiian(cls):
        return cls(["ham", "pineapple"])

    @classmethod
    def meat_festival(cls):
        return cls(["beef", "meatball", "bacon"])

    @classmethod
    def garden_feast(cls):
        return cls(["spinach", "olives", "mushroom"])
