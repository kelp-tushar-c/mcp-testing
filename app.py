from utils import calculate_total, format_currency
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
    ]

    total = calculate_total(items)

    print("=" * 40)
    print(config["app_name"])
    print("=" * 40)

    for item in items:
        print(f"{item['name']} - {format_currency(item['price'])}")

    print("-" * 40)
    print(f"Total: {format_currency(total)}")


if __name__ == "__main__":
    main()