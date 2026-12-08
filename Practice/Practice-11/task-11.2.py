import time


def intersection_quadratic(a: list[int], b: list[int]) -> list[int]:
    result: list[int] = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return result


def intersection_linear(a: list[int], b: list[int]) -> list[int]:
    set_b = set(b)
    seen: set[int] = set()
    result: list[int] = []
    for x in a:
        if x in set_b and x not in seen:
            seen.add(x)
            result.append(x)
    return result


if __name__ == "__main__":
    a = list(range(0, 10_000, 2))
    b = list(range(0, 10_000, 3))

    t0 = time.perf_counter()
    res_quad = intersection_quadratic(a, b)
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    res_lin = intersection_linear(a, b)
    t3 = time.perf_counter()

    print(f"Quadratic O(N*M): {t1 - t0:.6f} s, count: {len(res_quad)}")
    print(f"Linear O(N+M): {t3 - t2:.6f} s, count: {len(res_lin)}")