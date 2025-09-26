from datetime import UTC, datetime


def select_unit_price(base_price: float, rules: list[dict], quantity: int) -> float:
    applicable: list[dict] = []
    now = datetime.now(UTC).date()
    for r in rules:
        start = r.get("start_date")
        end = r.get("end_date")
        if start and str(start) > str(now):
            continue
        if end and str(end) < str(now):
            continue
        if quantity >= int(r.get("min_quantity", 0)):
            applicable.append(r)
    if not applicable:
        return float(base_price)
    applicable.sort(
        key=lambda r: (int(r.get("min_quantity", 0)), int(r.get("priority", 0))),
        reverse=True,
    )
    return float(applicable[0].get("unit_price", base_price))
