# Algorithm: Quick Sort
# Complexity: Θ(n * log(n))
# Author: Nuran Askarov


def quick_sort(arr):
    _sort(arr, 0, len(arr) - 1)


def _sort(arr, low, high):
    if low >= high:
        return

    idx = _partition(arr, low, high)
    _sort(arr, low, idx - 1)
    _sort(arr, idx + 1, high)


def _partition(arr, low, high):
    pivot = arr[high]
    idx = low - 1

    for i in range(low, high):
        if arr[i] > pivot:
            continue

        idx += 1
        arr[idx], arr[i] = arr[i], arr[idx]

    idx += 1
    arr[high], arr[idx] = arr[idx], pivot

    return idx
