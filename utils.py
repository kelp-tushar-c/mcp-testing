def calculate_total(items):
    total = 0

    for item in items:
        total += item["price"]

    return total


def format_currency(amount):
    return f"₹{amount:,.2f}"


def apply_discount(amount, discount_percent):
    discount = (discount_percent / 100) * amount
    return amount - discount