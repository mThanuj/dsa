import os
import random

import pytest

from benchmarks.utils import benchmark_with_memory
from dsa.arrays.majority_element_I import better, bruteforce, optimal

BASE_ARRAY = [1, 2, 3, 3, 2, 2, 2]

algorithms = pytest.mark.parametrize(
    "func",
    [bruteforce, better, optimal],
    ids=["bruteforce", "better", "optimal"],
)


benchmark_multipliers = pytest.mark.parametrize(
    "multiplier", [10, 100, 1_000, 10_000], ids=["", "", "", ""]
)


@algorithms
@benchmark_multipliers
def test_benchmark(benchmark, multiplier: int, request, func) -> None:
    arr = BASE_ARRAY * multiplier
    random.shuffle(arr)

    file = os.path.basename(request.node.fspath)
    benchmark.group = f"f={file} | x={multiplier:06d}"

    expected = optimal(arr.copy())
    result = benchmark_with_memory(benchmark, func, arr.copy())

    assert result == expected
