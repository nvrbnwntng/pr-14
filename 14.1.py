class Restaurant:
    def __init__(self, name, cuisine):
        self.name = name
        self.cuisine = cuisine


class IceCreamStand(Restaurant):
    def __init__(self, name):
        super().__init__(name, "Кафе-мороженое")
        self.flavors = ["Пломбир", "Шоколад", "Карамель"]

    def show_flavors(self):
        print(f"Сорта мороженого в {self.name}:")
        for f in self.flavors:
            print(f" - {f}")

stand = IceCreamStand("Мороженое-Куки")
stand.show_flavors()
