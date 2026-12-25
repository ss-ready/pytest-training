from score import calculate_score


def test_score_for_four_correct_answers():
    # Arrange — подготовка
    correct_answers = 4
    points_per_answer = 15

    # Act — действие
    actual = calculate_score(correct_answers, points_per_answer)

    # Assert — проверка
    assert actual == 60
