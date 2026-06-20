from dsa.arrays.longest_subarray_with_sum_k import bruteforce, better, optimal


def test_brute_force() -> None:
    assert bruteforce(arr=[1, 2, 3, 1, 1, 1, 1, 4, 2, 3], k=3) == 3


def test_better() -> None:
    assert better(arr=[1, 2, 3, 1, 1, 1, 1, 4, 2, 3], k=3) == 3


def test_better_with_zeros() -> None:
    assert better(arr=[2, 0, 0, 3], k=3) == 3


def test_better_with_negatives() -> None:
    assert better(arr=[2, -1, -1, 3], k=2) == 2


def test_better_with_zeros_and_negatives() -> None:
    assert better(arr=[2, -1, -1, 0, 0, 3], k=2) == 4


def test_optimal() -> None:
    assert optimal(arr=[1, 2, 3, 1, 1, 1, 1, 4, 2, 3], k=3) == 3


def test_optimal_with_zeros() -> None:
    assert optimal(arr=[2, 0, 0, 3], k=3) == 3


def test_optimal_with_negatives_fails() -> None:
    assert optimal(arr=[2, -1, -1, 3], k=2) != 2
