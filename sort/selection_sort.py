# Algorithm: Selection Sort
# Complexity: Θ(n²)
# Author: Nuran Askarov


def selection_sort(arr):
    l = len(arr)

    for i in range(l):

        min_idx = i
        for j in range(i + 1, l):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]
