import time


def benchmark_list_vs_set(n: int = 500_000, target: int = 499_999) -> tuple[float, float]:
    items_list = list(range(n))
    items_set = set(items_list)

    t0 = time.perf_counter()
    _ = target in items_list
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    _ = target in items_set
    t3 = time.perf_counter()

    return t1 - t0, t3 - t2


if __name__ == "__main__":
    list_duration, set_duration = benchmark_list_vs_set(500_000, 499_999)
    print(f"List search: {list_duration:.6f} s, Set search: {set_duration:.6f} s")