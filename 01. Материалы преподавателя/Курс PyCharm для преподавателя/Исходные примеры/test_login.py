from login import normalize_login


def test_normalize_login_with_spaces():
    # Arrange — подготовка данных
    login = "  Alice  "
    expected = "alice"

    # Act — вызов функции
    actual = normalize_login(login)

    # Assert — сравнение с заранее известным ожиданием по требованиям
    assert actual == expected
