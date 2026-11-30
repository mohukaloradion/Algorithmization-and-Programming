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
    return upper_bound(arr, target) - lower_bound(arr, target)


if __name__ == "__main__":
    data = [2, 5, 5, 5, 8, 11, 11, 14]

    assert count_occurrences(data, 5) == 3
    assert count_occurrences(data, 11) == 2
    assert count_occurrences(data, 7) == 0
    assert count_occurrences([], 5) == 0