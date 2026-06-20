import os

import pytest

from benchmarks.utils import benchmark_with_memory
from dsa.arrays.longest_subarray_with_sum_k import better, bruteforce, optimal

BASE_ARRAY = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]

algorithms = pytest.mark.parametrize(
    "func",
    [bruteforce, better, optimal],
    ids=["bruteforce", "better", "optimal"],
)


benchmark_multipliers = pytest.mark.parametrize(
    "multiplier", [10, 50, 100], ids=["", "", ""]
)


@algorithms
@benchmark_multipliers
def test_benchmark(benchmark, multiplier: int, request, func) -> None:
    arr = BASE_ARRAY * multiplier
    k = 3

    file = os.path.basename(request.node.fspath)
    benchmark.group = f"f={file} | x={multiplier:06d}"

    expected = optimal(arr.copy(), k)
    result = benchmark_with_memory(benchmark, func, arr.copy(), k)

    assert result == expected
