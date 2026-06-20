def benchmark_with_memory(benchmark, algorithm, *args, **kwargs):
    import tracemalloc

    def timed_fn():
        return algorithm(*args, **kwargs)

    result = benchmark(timed_fn)

    rounds = getattr(benchmark.stats, "rounds", None)
    if rounds is None:
        try:
            rounds = benchmark.stats["rounds"]
        except Exception:
            rounds = 1

    peaks = []

    for _ in range(rounds):
        tracemalloc.start()

        try:
            before_current, _ = tracemalloc.get_traced_memory()

            algorithm(*args, **kwargs)

            _, peak = tracemalloc.get_traced_memory()
            peaks.append(max(0, peak - before_current))
        finally:
            tracemalloc.stop()

    benchmark.extra_info["memory_avg_aux_kb"] = (
        sum(peaks) / len(peaks) / 1024 if peaks else 0
    )
    benchmark.extra_info["memory_max_aux_kb"] = max(peaks) / 1024 if peaks else 0

    return result
