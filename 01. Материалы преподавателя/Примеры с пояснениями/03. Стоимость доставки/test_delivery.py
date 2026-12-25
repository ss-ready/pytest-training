from delivery import calculate_delivery


def test_delivery_below_threshold():
    # Значение непосредственно перед границей: доставка ещё платная.
    assert calculate_delivery(4999) == 300


def test_delivery_at_threshold():
    # Включительность границы проверяется отдельно.
    # Этот тест выявит ошибку при замене >= на >.
    assert calculate_delivery(5000) == 0


def test_delivery_above_threshold():
    # Значение непосредственно после границы: доставка бесплатная.
    assert calculate_delivery(5001) == 0
