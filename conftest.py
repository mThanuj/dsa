import pytest
from tabulate import tabulate


def pytest_collection_modifyitems(items):
    for item in items:
        if "test_benchmark" in item.nodeid and "[" in item.name:
            new_name = item.name.split("[", 1)[1].rstrip("]")

            if "-" in new_name:
                new_name = new_name.split("-", 1)[1]

            item.name = new_name


def _get(bench, key, default=None):
    try:
        return bench[key]
    except Exception:
        return getattr(bench, key, default)


def _extra_info(bench):
    info = _get(bench, "extra_info", {})
    return info or {}


def _fmt_us(seconds):
    return f"{seconds * 1_000_000:,.4f}"


def _fmt_ops(value):
    return f"{value:,.4f}"


def _fmt_memory_kb(bench):
    memory = _extra_info(bench).get("memory_avg_aux_kb")
    if memory is None:
        return "-"
    return f"{memory:,.2f}"


@pytest.hookimpl(hookwrapper=True)
def pytest_benchmark_group_stats(config, benchmarks, group_by):
    outcome = yield

    groups = list(outcome.get_result())

    config._memory_benchmark_groups = groups

    outcome.force_result(groups)


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    yield

    groups = getattr(config, "_memory_benchmark_groups", None)
    if not groups:
        return

    tr = terminalreporter

    for group_name, benchmarks in groups:
        rows = []

        sorted_benchmarks = sorted(
            benchmarks,
            key=lambda b: _get(b, "mean", 0),
        )

        for bench in sorted_benchmarks:
            name = (
                _get(bench, "name")
                or _get(bench, "fullname")
                or _get(bench, "shortname")
                or "benchmark"
            )

            rows.append(
                [
                    name,
                    _fmt_us(_get(bench, "min", 0)),
                    _fmt_us(_get(bench, "mean", 0)),
                    _fmt_ops(_get(bench, "ops", 0)),
                    _get(bench, "rounds", 0),
                    _fmt_memory_kb(bench),
                ]
            )

        table = tabulate(
            rows,
            headers=[
                "Name",
                "Min (us)",
                "Mean (us)",
                "OPS",
                "Rounds",
                "Avg Aux Memory (KB)",
            ],
            tablefmt="rounded_grid",
            stralign="left",
            numalign="right",
        )

        tr.write_line("")
        tr.write_sep("-", f"benchmark with memory | {group_name}")
        tr.write_line(table)
