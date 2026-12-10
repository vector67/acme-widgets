def total_price(items):
    return sum(item["price"] * item["qty"] for item in items)


def discount(total, pct):
    if pct > 100:
        raise ValueError(f"discount percentage cannot exceed 100, got {pct}")
    return total - total * pct / 100
