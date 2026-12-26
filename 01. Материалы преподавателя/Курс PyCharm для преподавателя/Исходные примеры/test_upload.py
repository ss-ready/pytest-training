from upload import can_upload


def test_upload_below_limit():
    # Непосредственно перед границей загрузка разрешена.
    assert can_upload(9) is True


def test_upload_at_limit():
    # На границе загрузка тоже разрешена; этот тест обнаружит замену <= на <.
    assert can_upload(10) is True


def test_upload_above_limit():
    # Непосредственно после границы загрузка запрещена.
    assert can_upload(11) is False
