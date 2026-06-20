from dsa.arrays.stock_buy_and_sell import better, bruteforce, optimal


def test_bruteforce() -> None:
    assert bruteforce(arr=[7, 1, 5, 3, 6, 4]) == 5


def test_better() -> None:
    assert better(arr=[7, 1, 5, 3, 6, 4]) == 5


def test_optimal() -> None:
    assert optimal(arr=[7, 1, 5, 3, 6, 4]) == 5
