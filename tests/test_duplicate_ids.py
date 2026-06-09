from src.duplicate_ids import has_duplicate_ids


def test_no_duplicates():
    assert has_duplicate_ids([1, 2, 3]) is False


def test_with_duplicate():
    assert has_duplicate_ids([1, 2, 2, 3]) is True
