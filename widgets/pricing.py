MAX_PCT = 100


def total_price(items):
    return sum(item["price"] * item["qty"] for item in items)


def discount(total, pct):
    if pct > MAX_PCT:
        raise ValueError(f"discount percentage cannot exceed {MAX_PCT}, got {pct}")
    return total - total * pct / 100
