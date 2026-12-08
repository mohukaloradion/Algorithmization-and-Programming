import time


def benchmark_membership(n: int = 500_000, target: int = 499_999) -> tuple[float, float]:
    data_list = list(range(n))
    data_set = set(data_list)

    start_list = time.perf_counter()
    found_in_list = target in data_list
    end_list = time.perf_counter()
    list_time = end_list - start_list

    start_set = time.perf_counter()
    found_in_set = target in data_set
    end_set = time.perf_counter()
    set_time = end_set - start_set

    assert found_in_list is True
    assert found_in_set is True
    return list_time, set_time


if __name__ == "__main__":
    n = 500_000
    target = 499_999
    list_time, set_time = benchmark_membership(n, target)
    print(f"List search: ~{list_time:.6f} сек, Set search: ~{set_time:.6f} сек")