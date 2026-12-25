from order import calculate_total


def test_total_for_three_items():
    # Arrange — подготовка
    price = 120
    quantity = 3

    # Act — действие
    actual = calculate_total(price, quantity)

    # Assert — проверка
    assert actual == 360
