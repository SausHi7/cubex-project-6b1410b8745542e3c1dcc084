def tip_amount(bill, tip_percent):
    return round(bill * tip_percent / 100)

def split_bill(bill, people, tip_percent):
    total = bill * (1 + tip_percent / 100)
    return int(total // people)

def apply_discount(price, is_member):
    if is_member:
        return round(price * 0.9)
    return price

def format_receipt_line(item, qty, price):
    return f"{qty}x {item} - R{qty*price:.2f}"

def total_order(items):
    total = 0
    for i in items:
        total += i["qty"] * i["price"]
    return round(total, 2)