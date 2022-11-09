# Algorithm: Merge Sort
# Complexity: Θ(n * log(n))
# Author: Nuran Askarov


def merge_sort(arr):
    _sort(arr, 0, len(arr) - 1)


def _sort(arr, low, high):
    if low >= high:
        return

    mid = (low + high) // 2

    _sort(arr, low, mid)
    _sort(arr, mid + 1, high)

    _merge(arr, low, mid, high)


def _merge(arr, low, mid, high):
    left = arr[low : mid + 1]
    right = arr[mid + 1 : high + 1]

    left_len = len(left)
    right_len = len(right)

    i = 0
    j = 0
    k = low

    while i < left_len and j < right_len:
        g = left[i]
        h = right[j]

        if g <= h:
            arr[k] = g
            i += 1
        else:
            arr[k] = h
            j += 1

        k += 1

    while i < left_len:
        arr[k] = left[i]
        i += 1
        k += 1

    while j < right_len:
        arr[k] = right[j]
        j += 1
        k += 1
