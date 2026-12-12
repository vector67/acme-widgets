from widgets.invoices import Invoice


def discounted(invoice: Invoice, percent: float) -> float:
    return invoice.net - invoice.net * percent / 100


def bulk_discount(invoices: list[Invoice]) -> float:
    if len(invoices) > 10:
        return 5
    return 0


def loyalty_discount(years: int) -> float:
    return min(years, 5)
