class MenuItem:
    """Models each drink option."""

    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.cost = cost
        self.ingredients = {
            "water": water,
            "milk": milk,
            "coffee": coffee,
        }


class Menu:
    """Models the menu with drinks available."""

    def __init__(self):
        self.menu = [
            MenuItem(name="espresso", water=50,  milk=0,   coffee=18, cost=1.5),
            MenuItem(name="latte",    water=200, milk=150, coffee=24, cost=2.5),
            MenuItem(name="cappuccino", water=250, milk=100, coffee=24, cost=3.0),
        ]

    def get_items(self):
        """Returns all the names of the available menu items."""
        options = ""
        for item in self.menu:
            options += f"{item.name}/"
        return options.rstrip("/")

    def find_drink(self, order_name):
        """Searches the menu for a particular drink by name. Returns MenuItem if found, otherwise None."""
        for item in self.menu:
            if item.name == order_name:
                return item
        print("Sorry, that drink is not available.")
        return None
