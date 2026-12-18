
import csv
import re
from pathlib import Path

base_dir = Path(__file__).parent

raw_orders_file = base_dir / "retail_sales_raw.csv"
clean_orders_file = base_dir / "retail_sales_clean.csv"


def read_orders():
    with open(raw_orders_file, "r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def remove_duplicates(orders):
    unique_orders = []
    seen = set()

    for order in orders:
        key = tuple(order.values())
        if key not in seen:
            unique_orders.append(order)
            seen.add(key)

    return unique_orders


def clean_customer_name(name):
    return re.sub(r"\s+", " ", name.strip()).title()


def clean_payment_method(payment):
    payment = re.sub(r"\s+", "", payment.strip().lower())

    methods = {
        "upi": "UPI",
        "card": "Card",
        "cash": "Cash",
        "netbanking": "Net Banking"
    }

    return methods.get(payment, payment.title())


def clean_order_status(status):
    return status.strip().title()


def clean_discount(discount):
    if discount.strip() == "":
        return 0.0
    return float(discount)


def calculate_total(quantity, price, discount):
    return float(quantity) * float(price) * (1 - discount)


def clean_orders(orders):
    cleaned_data = []

    for order in orders:
        order["CustomerName"] = clean_customer_name(order["CustomerName"])
        order["PaymentMethod"] = clean_payment_method(order["PaymentMethod"])
        order["OrderStatus"] = clean_order_status(order["OrderStatus"])
        order["Discount"] = clean_discount(order["Discount"])

        order["TotalAmount"] = round(
            calculate_total(
                order["Quantity"],
                order["UnitPrice"],
                order["Discount"]
            ), 2
        )

        cleaned_data.append(order)

    return cleaned_data


def save_orders(orders):
    with open(clean_orders_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=orders[0].keys())
        writer.writeheader()
        writer.writerows(orders)


def main():
    orders = read_orders()

    print("Original Records:", len(orders))

    orders = remove_duplicates(orders)
    print("After Removing Duplicates:", len(orders))

    orders = clean_orders(orders)
    save_orders(orders)

    print("Cleaned Records:", len(orders))


main()
