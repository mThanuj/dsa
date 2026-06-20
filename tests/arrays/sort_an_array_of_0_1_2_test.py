from dsa.arrays.sort_an_array_of_0_1_2 import bruteforce, better, optimal


def test_bruteforce() -> None:
    assert bruteforce(arr=[0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]) == sorted(
        [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]
    )


def test_better() -> None:
    assert better(arr=[0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]) == sorted(
        [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]
    )


def test_optimal() -> None:
    assert optimal(arr=[0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]) == sorted(
        [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]
    )
