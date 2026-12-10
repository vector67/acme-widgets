def total_price(items):
    t = 0
    for i in items:
        t = t + i["price"] * i["qty"]
    return t


def discount(total, pct):
    return total - total * pct / 100
