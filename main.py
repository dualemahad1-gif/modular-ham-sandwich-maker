import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


resources = data.resources
recipes = data.recipes

sandwich_maker = SandwichMaker(resources)
cashier = Cashier()


def main():
    is_on = True
    while is_on:
        choice = input("What would you like? (small/ medium/ large/ off/ report): ").lower()

        if choice == "off":
            is_on = False

        elif choice == "report":
            print(f"Bread: {sandwich_maker.machine_resources['bread']} slice(s)")
            print(f"Ham: {sandwich_maker.machine_resources['ham']} slice(s)")
            print(f"Cheese: {sandwich_maker.machine_resources['cheese']} pound(s)")

        elif choice in recipes:
            order_ingredients = recipes[choice]["ingredients"]
            cost = recipes[choice]["cost"]

            if sandwich_maker.check_resources(order_ingredients):
                coins = cashier.process_coins()
                if cashier.transaction_result(coins, cost):
                    sandwich_maker.make_sandwich(choice, order_ingredients)

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
