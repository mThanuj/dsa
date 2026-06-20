from dsa.arrays.rearrange_array_elements_by_sign_equal_positives_and_negatives import (
    better,
    bruteforce,
    optimal,
)


def test_bruteforce() -> None:
    assert bruteforce([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]


def test_better() -> None:
    assert better([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]


def test_optimal() -> None:
    assert optimal([3, 1, -2, -5, 2, -4]) == [3, -2, 1, -5, 2, -4]
