from services.pricing_service import select_unit_price


def test_select_unit_price_no_rules():
    assert select_unit_price(10.0, [], 1) == 10.0


def test_select_unit_price_bulk_applies():
    rules = [
        {"min_quantity": 12, "unit_price": 9.0, "priority": 0},
    ]
    assert select_unit_price(10.0, rules, 12) == 9.0


def test_select_unit_price_higher_min_quantity_wins():
    rules = [
        {"min_quantity": 5, "unit_price": 9.5, "priority": 0},
        {"min_quantity": 10, "unit_price": 9.0, "priority": 0},
    ]
    assert select_unit_price(10.0, rules, 10) == 9.0


def test_select_unit_price_priority_breaks_ties():
    rules = [
        {"min_quantity": 10, "unit_price": 9.2, "priority": 1},
        {"min_quantity": 10, "unit_price": 9.0, "priority": 5},
    ]
    assert select_unit_price(10.0, rules, 12) == 9.0


def test_select_unit_price_date_window_filters():
    rules = [
        {
            "min_quantity": 1,
            "unit_price": 8.0,
            "priority": 0,
            "start_date": "2999-01-01",
        },
    ]
    assert select_unit_price(10.0, rules, 1) == 10.0
