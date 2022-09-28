# Algorithm: Linear Search
# Complexity: Θ(n)
# Author: Nuran Askarov


def linear_search(arr, target):
	l = len(arr)

	for i in range(l):
		if arr[i] == target:
			return i

	return -1
