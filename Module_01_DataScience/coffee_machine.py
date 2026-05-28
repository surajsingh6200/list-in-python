from abc import ABC, abstractmethod


class Coffee(ABC):
    """Abstract coffee recipe wrapped by concrete drink classes."""

    def __init__(self, name, ingredients, price, art):
        self.name = name
        self.__ingredients = ingredients
        self.__price = price
        self.__art = art

    def show_menu_line(self, number):
        print(f"{number}. {self.name:<14} Rs {self.__price}")

    def show_recipe(self):
        print(f"\nRecipe for {self.name}")
        print("-" * 28)
        for ingredient, amount in self.__ingredients.items():
            print(f"{ingredient:<14}: {amount}")
        print(f"Price         : Rs {self.__price}")

    def print_hash_image(self):
        print(f"\n{self.name} hash image")
        print("-" * 28)
        print(self.__art)

    def prepare(self):
        print(f"\nPreparing {self.name}...")
        self.grind_or_mix()
        self.brew()
        self.add_toppings()
        print(f"{self.name} is ready. Enjoy!\n")

    @abstractmethod
    def grind_or_mix(self):
        pass

    @abstractmethod
    def brew(self):
        pass

    @abstractmethod
    def add_toppings(self):
        pass


class Latte(Coffee):
    def __init__(self):
        super().__init__(

              "Latte",
            {
                "Espresso": "1 shot",
                "Milk": "200 ml steamed",
                "Foam": "thin layer",
                "Sugar": "optional",
            },
            160,
            r"""
        ( (
         ) )
      #########
     #  LATTE  #
     #   ~~~   #
     #  ####   #
      #########
        |___|
""",
        )

    def grind_or_mix(self):
        print("Grinding medium-roast coffee beans.")

    def brew(self):
        print("Brewing one espresso shot and adding steamed milk.")

    def add_toppings(self):
        print("Finishing with a soft milk foam layer.")


class Matcha(Coffee):
    def __init__(self):
        super().__init__(
            "Matcha",
            {
                "Matcha": "2 tsp powder",
                "Water": "60 ml hot",
                "Milk": "180 ml steamed",
                "Honey": "1 tsp optional",
            },
            180,
            r"""
         .-.
       .'###'.
      / MATCHA\
     |  #####  |
     |  ## ##  |
      \_______/
        |___|
""",
        )

    def grind_or_mix(self):
        print("Sifting matcha powder for a smooth texture.")

    def brew(self):
        print("Whisking matcha with hot water, then adding steamed milk.")

    def add_toppings(self):
        print("Adding a light honey drizzle if requested.")


class Cappuccino(Coffee):
    def __init__(self):
        super().__init__(
            "Cappuccino",
            {
                "Espresso": "1 shot",
                "Milk": "100 ml steamed",
                "Foam": "100 ml thick",
                "Cocoa": "dusting",
            },
            150,
            r"""
        )  )
       (  (
      #########
     # CAPPUC. #
     # ####### #
     #  #####  #
      #########
        |___|
""",
        )

    def grind_or_mix(self):
        print("Grinding bold coffee beans.")

    def brew(self):
        print("Brewing espresso and balancing it with steamed milk.")

    def add_toppings(self):
        print("Adding thick foam and a cocoa dusting.")


class Mocha(Coffee):
    def __init__(self):
        super().__init__(
            "Mocha",
            {
                "Espresso": "1 shot",
                "Chocolate": "2 tbsp",
                "Milk": "180 ml steamed",
                "Cream": "optional",
            },
            190,
            r"""
       ~ ~ ~
      #########
     #  MOCHA  #
     #  # # #  #
     # ####### #
      #########
        |___|
""",
        )

    def grind_or_mix(self):
        print("Grinding coffee beans and melting chocolate.")

    def brew(self):
        print("Mixing espresso with chocolate and steamed milk.")

    def add_toppings(self):
        print("Adding cream for a rich finish.")


class CoffeeMachine:
    def __init__(self):
        self.__drinks = [Latte(), Matcha(), Cappuccino(), Mocha()]

    def run(self):
        print("Welcome to the OOP Coffee Machine")
        while True:
            self.__show_menu()
            choice = input("\nChoose a drink number, or q to quit: ").strip().lower()

            if choice == "q":
                print("Machine shutting down. Goodbye!")
                break

            drink = self.__get_drink(choice)
            if drink is None:
                print("Invalid choice. Please try again.")
                continue

            drink.print_hash_image()
            drink.show_recipe()
            drink.prepare()

    def __show_menu(self):
        print("\nAvailable drinks")
        print("-" * 28)
        for index, drink in enumerate(self.__drinks, start=1):
            drink.show_menu_line(index)

    def __get_drink(self, choice):
        if not choice.isdigit():
            return None

        index = int(choice) - 1
        if 0 <= index < len(self.__drinks):
            return self.__drinks[index]
        return None


if __name__ == "__main__":
    CoffeeMachine().run()