import os
import sys

if len(sys.argv) < 3:
    print("Usage: python create-problem.py <topic_name> <problem_name>")
    exit(1)

topic = sys.argv[1]
problem = sys.argv[2]

topic_path = os.path.join("src", "dsa", topic)
benchmark_path = os.path.join("benchmarks", topic)
test_path = os.path.join("tests", topic)

os.makedirs(topic_path, exist_ok=True)
os.makedirs(benchmark_path, exist_ok=True)
os.makedirs(test_path, exist_ok=True)

problem_file_path = os.path.join(topic_path, f"{problem}.py")
benchmark_file_path = os.path.join(benchmark_path, f"{problem}_benchmark_test.py")
test_file_path = os.path.join(test_path, f"{problem}_test.py")

print("Enter full parameter list (e.g., arr: list[int], target: int):")
params = input("\t")

print("Enter return type (e.g., int, list[int], bool):")
return_type = input("\t")

problem_template = f"""def bruteforce({params}) -> {return_type}:
    pass

def better({params}) -> {return_type}:
    pass

def optimal({params}) -> {return_type}:
    pass
"""

benchmark_template = f"""import os
import pytest

from dsa.{topic}.{problem} import bruteforce, better, optimal

BASE_ARRAY = [1, 2, 3, 4, 5]

algorithms = pytest.mark.parametrize(
    "func",
    [bruteforce, better, optimal],
    ids=["bruteforce", "better", "optimal"],
)

benchmark_multipliers = pytest.mark.parametrize(
    "multiplier",
    [10, 50, 100],
    ids=["", "", ""]
)


@algorithms
@benchmark_multipliers
def test_benchmark(benchmark, multiplier: int, request, func) -> None:
    arr = BASE_ARRAY * multiplier

    file = os.path.basename(request.node.fspath)
    benchmark.group = f"f={{file}} | x={{multiplier:06d}}"

    expected = optimal(<your-arguments-here>)
    result = benchmark(lambda: func(<your-arguments-here>))

    assert result == expected
"""

test_template = f"""from dsa.{topic}.{problem} import better, bruteforce, optimal


def test_bruteforce() -> None:
    assert bruteforce(<your-args>) == expected


def test_better() -> None:
    assert better(<your-args>) == expected


def test_optimal() -> None:
    assert optimal(<your-args>) == expected
"""

files = [
    (problem_file_path, problem_template),
    (benchmark_file_path, benchmark_template),
    (test_file_path, test_template),
]

for path, content in files:
    if not os.path.exists(path):
        with open(path, "w") as f:
            f.write(content)


print("✅ Created:")
for path, _ in files:
    print(f"  - {path}")
