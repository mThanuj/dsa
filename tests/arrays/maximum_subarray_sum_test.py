from dsa.arrays.maximum_subarray_sum import better, bruteforce, optimal


def test_brute_force() -> None:
    assert bruteforce(arr=[-2, -3, 4, -1, -2, 1, 5, -3]) == 7


def test_better() -> None:
    assert better(arr=[-2, -3, 4, -1, -2, 1, 5, -3]) == 7


def test_optimal() -> None:
    assert optimal(arr=[-2, -3, 4, -1, -2, 1, 5, -3]) == 7
