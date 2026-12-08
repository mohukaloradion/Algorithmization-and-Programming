def fast_power(base: int | float, exp: int) -> float:
    if exp == 0:
        return 1.0
    if exp < 0:
        return 1.0 / fast_power(base, -exp)

    half = fast_power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return base * half * half


if __name__ == "__main__":
    assert fast_power(2, 10) == 1024
    assert fast_power(3, 0) == 1
    assert fast_power(2, -2) == 0.25
    assert fast_power(5, 3) == 125