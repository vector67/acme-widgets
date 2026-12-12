COUPON_CODE = "ACME10"


def coupon_value(code: str) -> float:
    return 10.0 if code == COUPON_CODE else 0.0
