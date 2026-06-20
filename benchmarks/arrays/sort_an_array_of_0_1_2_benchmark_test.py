import os

import pytest

from benchmarks.utils import benchmark_with_memory
from dsa.arrays.sort_an_array_of_0_1_2 import better, bruteforce, optimal

BASE_ARRAY = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0]

algorithms = pytest.mark.parametrize(
    "func",
    [bruteforce, better, optimal],
    ids=["bruteforce", "better", "optimal"],
)


benchmark_multipliers = pytest.mark.parametrize(
    "multiplier", [100, 1_000, 10_000], ids=["", "", ""]
)


@algorithms
@benchmark_multipliers
def test_benchmark(benchmark, multiplier: int, request, func) -> None:
    arr = BASE_ARRAY * multiplier

    file = os.path.basename(request.node.fspath)
    benchmark.group = f"f={file} | x={multiplier:06d}"

    expected = optimal(arr.copy())
    result = benchmark_with_memory(benchmark, func, arr.copy())

    assert result == expected
