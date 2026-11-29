def bubble_sort(arr: list[int]) -> list[int]:
    a = arr.copy()
    n = len(a)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break

    return a


if __name__ == "__main__":
    data1 = [64, 34, 25, 12, 22, 11, 90]
    assert bubble_sort(data1) == [11, 12, 22, 25, 34, 64, 90]
    assert bubble_sort([]) == []
    assert bubble_sort([5]) == [5]