def counting_sort(arr: list[int]) -> list[int]:
    if not arr:
        return []

    max_val = max(arr)
    counts = [0] * (max_val + 1)

    for num in arr:
        counts[num] += 1

    sorted_arr: list[int] = []
    for value, freq in enumerate(counts):
        sorted_arr.extend([value] * freq)

    return sorted_arr


if __name__ == "__main__":
    sample = [4, 2, 2, 8, 3, 3, 1, 0, 4, 0]
    print(counting_sort(sample))