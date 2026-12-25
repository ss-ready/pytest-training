from order import calculate_total  # Импортируем функцию, а не запускаем всё приложение.


def test_total_for_three_items():
    # Arrange: данные сценария. Из требований заранее знаем ожидаемые 360 рублей.
    price = 120
    quantity = 3

    # Act: один вызов проверяемой функции. actual — фактический результат.
    actual = calculate_total(price, quantity)

    # Assert: сравнение с независимо рассчитанным ожиданием.
    # Не вычисляем 360 повторением формулы реализации.
    assert actual == 360
