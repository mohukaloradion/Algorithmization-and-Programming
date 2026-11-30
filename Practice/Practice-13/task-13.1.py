def binary_search(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    data = [3, 7, 12, 18, 24, 31, 45, 59]

    assert binary_search(data, 18) == 3
    assert binary_search(data, 3) == 0
    assert binary_search(data, 59) == 7
    assert binary_search(data, 20) == -1
    assert binary_search([], 10) == -1