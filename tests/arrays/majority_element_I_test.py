from dsa.arrays.majority_element_I import better, bruteforce, optimal


def test_brute_force() -> None:
    assert bruteforce(arr=[1, 2, 3, 3, 2, 2, 2]) == 2


def test_better() -> None:
    assert better(arr=[1, 2, 3, 3, 2, 2, 2]) == 2


def test_optimal() -> None:
    assert optimal(arr=[1, 2, 3, 3, 2, 2, 2]) == 2
