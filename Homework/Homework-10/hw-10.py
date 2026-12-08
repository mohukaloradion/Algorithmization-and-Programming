def digital_root(n: int) -> int:
    n = abs(n)
    if n < 10:
        return n
    digit_sum = sum(int(ch) for ch in str(n))
    return digital_root(digit_sum)


if __name__ == "__main__":
    number = 9875
    result = digital_root(number)
    print(f"Цифровий корінь: {result}")
    assert result == 2
    assert digital_root(0) == 0
    assert digital_root(7) == 7
    assert digital_root(1234) == 1