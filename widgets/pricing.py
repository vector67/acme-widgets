def total_price(items):
    total = 0
    for i in items:
        total = total + i["price"] * i["qty"]
    return total


def discount(total, pct):
    if pct > 100:
        raise ValueError(f"discount percentage cannot exceed 100, got {pct}")
    return total - total * pct / 100
