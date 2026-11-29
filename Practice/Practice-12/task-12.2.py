def counting_sort(arr: list[int]) -> list[int]:
    if not arr:
        return []

    max_val = max(arr)
    count = [0] * (max_val + 1)

    for num in arr:
        count[num] += 1

    for i in range(1, len(count)):
        count[i] += count[i - 1]

    output = [0] * len(arr)
    for num in reversed(arr):
        count[num] -= 1
        output[count[num]] = num

    return output


if __name__ == "__main__":
    data2 = [4, 2, 2, 8, 3, 3, 1]
    assert counting_sort(data2) == [1, 2, 2, 3, 3, 4, 8]
    assert counting_sort([]) == []
    assert counting_sort([0, 5, 0, 2]) == [0, 0, 2, 5]