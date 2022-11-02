# Algorithm: Insertion Sort
# Complexity: Θ(n²)
# Author: Nuran Askarov


def insertion_sort(arr):
    l = len(arr)

    for i in range(1, l):
        k = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > k:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = k
