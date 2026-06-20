import os

import pytest

from benchmarks.utils import benchmark_with_memory
from dsa.arrays.rearrange_array_elements_by_sign_equal_positives_and_negatives import (
    better,
    bruteforce,
    optimal,
)

BASE_ARRAY = [3, 1, -2, -5, 2, -4]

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

    file = os.path.basename(request.node.fspath)
    benchmark.group = f"f={file} | x={multiplier:06d}"

    expected = optimal(arr.copy())
    result = benchmark_with_memory(benchmark, func, arr.copy())

    assert result == expected
