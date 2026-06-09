"""Detect duplicate IDs in linear time."""


def has_duplicate_ids(ids: list[int]) -> bool:
    seen: set[int] = set()
    for item in ids:
        if item in seen:
            return True
        seen.add(item)
    return False
