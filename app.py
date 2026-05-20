from utils import calculate_total, format_currency, apply_discount
import json

CONFIG_FILE = "config.json"


def load_config():
    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def main():
    config = load_config()

    items = [
        {"name": "Laptop", "price": 50000},
        {"name": "Mouse", "price": 1200},
        {"name": "Keyboard", "price": 2500},
        {"name": "CPU", "price": 25000},
        {"name": "Graphics Card", "price": 125000},
    ]

    total = calculate_total(items)
    discounted_total = apply_discount(total, 10)


    print("=" * 40)
    print(config["app_name"])
    print("=" * 40)

    for item in items:
        print(f"{item['name']} - {format_currency(item['price'])}")

    print("-" * 40)
    print(f"Total: {format_currency(total)}")

    print(f"Discounted Total: {format_currency(discounted_total)}")


if __name__ == "__main__":
    main()