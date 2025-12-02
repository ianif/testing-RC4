from inventory import Inventory
from utils import calculate_discount

def main():
    inv = Inventory()

    inv.add_item("banana", 10)

    price = 100
    discount = 20
    discounted_price = calculate_discount(price, discount)

    print(f"Final price is: {discounted_price}")

if __name__ == "__main__":
    main()