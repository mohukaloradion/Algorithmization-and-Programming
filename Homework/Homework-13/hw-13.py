def lower_bound(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr)
    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] >= target:
            high = mid
        else:
            low = mid + 1
    return low


def upper_bound(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr)
    while low < high:
        mid = low + (high - low) // 2
        if arr[mid] > target:
            high = mid
        else:
            low = mid + 1
    return low


def count_occurrences(arr: list[int], target: int) -> int:
    left = lower_bound(arr, target)
    right = upper_bound(arr, target)
    return right - left


if __name__ == "__main__":
    arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
    target = 4
    result = count_occurrences(arr, target)
    print(f"Кількість входжень: {result}")
    assert result == 3
    assert count_occurrences(arr, 7) == 0
    assert count_occurrences([], 4) == 0