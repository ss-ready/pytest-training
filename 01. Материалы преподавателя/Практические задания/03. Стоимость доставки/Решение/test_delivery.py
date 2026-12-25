from delivery import calculate_delivery


def test_delivery_below_threshold():
    assert calculate_delivery(4999) == 300


def test_delivery_at_threshold():
    assert calculate_delivery(5000) == 0


def test_delivery_above_threshold():
    assert calculate_delivery(5001) == 0
