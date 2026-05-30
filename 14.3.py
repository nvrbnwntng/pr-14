import tkinter as tk
from tkinter import messagebox


class Restaurant:
    def __init__(self, name, cuisine_type, rating=0):
        self.restaurant_name = name
        self.cuisine_type = cuisine_type
        self.rating = rating


class IceCreamStand(Restaurant):
    def __init__(self, name, location="", hours=""):
        super().__init__(name, "Мороженое-Куки")
        self.location = location
        self.opening_hours = hours
        self.flavors = ["Пломбир", "Шоколад", "Карамель"]
        self.types = {
            "На палочке": ["Эскимо"],
            "Мягкое": ["Рожок"]
        }

    def add_flavor(self, flavor):
        if flavor and flavor not in self.flavors:
            self.flavors.append(flavor)
            return True
        return False

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            return True
        return False

    def has_flavor(self, flavor):
        return flavor in self.flavors

    def add_type_item(self, type_name, item):
        if type_name in self.types and item and item not in self.types[type_name]:
            self.types[type_name].append(item)
            return True
        return False

    def remove_type_item(self, type_name, item):
        if type_name in self.types and item in self.types[type_name]:
            self.types[type_name].remove(item)
            return True
        return False

    def get_types_list(self):
        return list(self.types.keys())

cafe = IceCreamStand("Мороженое", "Радуга")

def update_flavors_listbox():
    listbox_flavors.delete(0, tk.END)
    for flavor in cafe.flavors:
        listbox_flavors.insert(tk.END, flavor)


def update_types_listbox():
    listbox_types.delete(0, tk.END)
    for type_name, items in cafe.types.items():
        listbox_types.insert(tk.END, f"{type_name}: {', '.join(items)}")


def add_flavor():
    flavor = entry_flavor.get().strip()
    if flavor:
        if cafe.add_flavor(flavor):
            update_flavors_listbox()
            entry_flavor.delete(0, tk.END)
            messagebox.showinfo("Успех", f"Сорт '{flavor}' добавлен!")
        else:
            messagebox.showwarning("Ошибка", f"Сорт '{flavor}' уже существует!")
    else:
        messagebox.showwarning("Ошибка", "Введите название сорта!")


def remove_flavor():
    selection = listbox_flavors.curselection()
    if selection:
        flavor = listbox_flavors.get(selection[0])
        if cafe.remove_flavor(flavor):
            update_flavors_listbox()
            messagebox.showinfo("Успех", f"Сорт '{flavor}' удален!")
    else:
        messagebox.showwarning("Ошибка", "Выберите сорт для удаления!")


def check_flavor():
    flavor = entry_flavor.get().strip()
    if flavor:
        if cafe.has_flavor(flavor):
            messagebox.showinfo("Результат", f"Сорт '{flavor}' есть в наличии!")
        else:
            messagebox.showinfo("Результат", f"Сорта '{flavor}' нет в наличии.")
    else:
        messagebox.showwarning("Ошибка", "Введите название сорта для проверки!")


def add_type_item_gui():
    type_name = var_type.get()
    item = entry_type_item.get().strip()
    if type_name and item:
        if cafe.add_type_item(type_name, item):
            update_types_listbox()
            entry_type_item.delete(0, tk.END)
            messagebox.showinfo("Успех", f"'{item}' добавлен в раздел '{type_name}'!")
        else:
            messagebox.showwarning("Ошибка", f"'{item}' уже есть в разделе '{type_name}'!")
    else:
        messagebox.showwarning("Ошибка", "Выберите тип и введите название!")

def remove_type_item_gui():
    type_name = var_type.get()
    item = entry_type_item.get().strip()
    if type_name and item:
        if cafe.remove_type_item(type_name, item):
            update_types_listbox()
            entry_type_item.delete(0, tk.END)
            messagebox.showinfo("Успех", f"'{item}' удален из раздела '{type_name}'!")
        else:
            messagebox.showwarning("Ошибка", f"'{item}' не найден в разделе '{type_name}'!")
    else:
        messagebox.showwarning("Ошибка", "Выберите тип и введите название!")


def show_types():
    types_info = ""
    for type_name, items in cafe.types.items():
        types_info += f"{type_name}: {', '.join(items)}\n"
    messagebox.showinfo("Типы мороженого", types_info)


def check_something():
    messagebox.showinfo("Проверка", "Название: Мороженое\nРадуга\nКухня: Мороженое-Куки")

root = tk.Tk()
root.title("Управление Мороженое-Куки")
root.geometry("500x550")
root.resizable(False, False)

frame_flavors = tk.LabelFrame(root, text="Сорта мороженого (вкусы)", padx=10, pady=10)
frame_flavors.pack(fill="both", padx=10, pady=5)

listbox_flavors = tk.Listbox(frame_flavors, height=4)
listbox_flavors.pack(fill="x", padx=5, pady=5)
update_flavors_listbox()

frame_flavor_buttons = tk.Frame(frame_flavors)
frame_flavor_buttons.pack(fill="x", pady=5)

entry_flavor = tk.Entry(frame_flavor_buttons, width=20)
entry_flavor.pack(side="left", padx=5)

tk.Button(frame_flavor_buttons, text="Добавить", command=add_flavor, bg="lightgreen").pack(side="left", padx=5)
tk.Button(frame_flavor_buttons, text="Удалить", command=remove_flavor, bg="lightcoral").pack(side="left", padx=5)
tk.Button(frame_flavor_buttons, text="Проверить", command=check_flavor, bg="lightblue").pack(side="left", padx=5)

frame_types = tk.LabelFrame(root, text="Типы мороженого", padx=10, pady=10)
frame_types.pack(fill="both", padx=10, pady=5)

listbox_types = tk.Listbox(frame_types, height=3)
listbox_types.pack(fill="x", padx=5, pady=5)
update_types_listbox()

frame_type_controls = tk.Frame(frame_types)
frame_type_controls.pack(fill="x", pady=5)

var_type = tk.StringVar(value="На палочке")
tk.OptionMenu(frame_type_controls, var_type, *cafe.get_types_list()).pack(side="left", padx=5)

entry_type_item = tk.Entry(frame_type_controls, width=15)
entry_type_item.pack(side="left", padx=5)

tk.Button(frame_type_controls, text="Добавить", command=add_type_item_gui, bg="lightgreen").pack(side="left", padx=2)
tk.Button(frame_type_controls, text="Удалить", command=remove_type_item_gui, bg="lightcoral").pack(side="left", padx=2)
tk.Button(frame_type_controls, text="Список типов", command=show_types, bg="lightyellow").pack(side="left", padx=2)

frame_info = tk.Frame(root, pady=10)
frame_info.pack(fill="x", padx=10, pady=10)

tk.Label(frame_info, text="Название: Мороженое", font=("Arial", 10, "bold")).pack()
tk.Label(frame_info, text="Радуга", fg="blue").pack()
tk.Label(frame_info, text="Кухня: Мороженое-Куки").pack()

tk.Button(root, text="Проверить", command=check_something, bg="lightblue", width=20).pack(pady=10)

root.mainloop()
