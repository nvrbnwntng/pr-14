class Restaurant:
    def __init__(self, name, cuisine_type, rating=0):
        self.restaurant_name = name
        self.cuisine_type = cuisine_type
        self.rating = rating

class IceCreamStand(Restaurant):
    def __init__(self, name, location, hours, rating=0):
        super().__init__(name, "Мороженое-Куки", rating)
        self.location = location
        self.opening_hours = hours
        self.flavors = ["Пломбир", "Шоколад", "Карамель"]
        self.stick = ["Эскимо"]
        self.soft = ["Рожок"]

    def add_flavor(self, f): self.flavors.append(f)

    def remove_flavor(self, f):
        if f in self.flavors: self.flavors.remove(f)

    def has_flavor(self, f): return f in self.flavors

    def add_stick(self, f): self.stick.append(f)

    def remove_stick(self, f): self.stick.remove(f) if f in self.stick else None

    def show_stick(self): print("На палочке:", ", ".join(self.stick))

    def add_soft(self, f): self.soft.append(f)

    def remove_soft(self, f): self.soft.remove(f) if f in self.soft else None

    def show_soft(self): print("Мягкое:", ", ".join(self.soft))

cafe = IceCreamStand("Мороженое-Куки", "Лиговский проспект 31", "8-20", 5)

print(f"        ^{cafe.restaurant_name}^ :3")
print("="*35)
print(f"{cafe.location}")
print(f"{cafe.opening_hours}")
print(f"Рейтинг: {cafe.rating}")
print(f"Сорта: {', '.join(cafe.flavors)}")
cafe.show_stick()
cafe.show_soft()
print("="*35 + "\n")

cafe.add_flavor("Ананас")
cafe.add_stick("Фруктовый лед")

print(f"Есть Карамель? {cafe.has_flavor('Карамель')}")
print(f"Есть ананас? {cafe.has_flavor('Ананас')}")

print(f"Обновленные сорта: {', '.join(cafe.flavors)}")
cafe.show_stick()
