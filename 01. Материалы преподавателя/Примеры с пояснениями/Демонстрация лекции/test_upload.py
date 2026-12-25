from upload import can_upload


def test_upload_below_limit():
    assert can_upload(9) is True


def test_upload_at_limit():
    assert can_upload(10) is True


def test_upload_above_limit():
    assert can_upload(11) is False
