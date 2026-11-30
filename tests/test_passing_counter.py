from src.passing_counter import count_passing


def test_counts_passing_scores():
    assert count_passing([60, 75, 88, 74, 100]) == 3
    assert count_passing([50, 80, 90], threshold=85) == 1


def test_handles_empty_list():
    assert count_passing([]) == 0
