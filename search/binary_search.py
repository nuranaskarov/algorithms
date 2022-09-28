# Algorithm: Binary Search
# Complexity: Θ(log(n))
# Author: Nuran Askarov


def binary_search(arr, target):
	l = len(arr)

	low = 0
	high = l - 1

	while low <= high:
		mid = (low + high) // 2
		mid_elem = arr[mid]

		if mid_elem == target:
			return mid

		if mid_elem < target:
			low = mid + 1
		else:
			high = mid - 1

	return -1
