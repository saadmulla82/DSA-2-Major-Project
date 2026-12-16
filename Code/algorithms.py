"""
Maximum Contiguous Gain Analyzer - three approaches.

Conventions (state these in your report):
  * Indices are ZERO-BASED and INCLUSIVE: (sum, start, end).
  * The subarray must be NON-EMPTY.
  * TIE RULE: if several subarrays share the maximum sum, return the one with
    the smallest start index; if still tied, the smallest end index.
  * Invalid input (not a list, empty list, non-integers) raises an error.
"""


def validate(arr):
    """Reject invalid input before any algorithm runs."""
    if not isinstance(arr, (list, tuple)):
        raise TypeError("Input must be a list of integers.")
    if len(arr) == 0:
        raise ValueError("Input array must not be empty.")
    for x in arr:
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError(f"All values must be integers, got {x!r}.")


def exhaustive(arr):
    """Approach 1: try every (start, end) and re-add the numbers each time.
    Time O(n^3), extra space O(1)."""
    validate(arr)
    n = len(arr)
    best_sum, best_start, best_end = arr[0], 0, 0
    for start in range(n):
        for end in range(start, n):
            total = 0
            for k in range(start, end + 1):      # the extra loop -> O(n^3)
                total += arr[k]
            if total > best_sum:                 # strict '>' keeps earliest tie
                best_sum, best_start, best_end = total, start, end
    return best_sum, best_start, best_end


def prefix_sums(arr):
    """Approach 2: prefix[i] = sum of arr[0..i-1], so
    sum(start..end) = prefix[end+1] - prefix[start] in O(1).
    Time O(n^2), extra space O(n)."""
    validate(arr)
    n = len(arr)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + arr[i]
    best_sum, best_start, best_end = arr[0], 0, 0
    for start in range(n):
        for end in range(start, n):
            total = prefix[end + 1] - prefix[start]
            if total > best_sum:
                best_sum, best_start, best_end = total, start, end
    return best_sum, best_start, best_end


def kadane(arr):
    """Approach 3: one pass, running sum, reset when it goes negative.
    Time O(n), extra space O(1)."""
    validate(arr)
    current_sum = arr[0]          # start from first element, NOT 0,
    current_start = 0             # so all-negative arrays work
    best_sum, best_start, best_end = arr[0], 0, 0
    for i in range(1, len(arr)):
        if current_sum < 0:       # a negative running sum can only hurt
            current_sum = arr[i]
            current_start = i
        else:
            current_sum += arr[i]
        if current_sum > best_sum:    # strict '>' keeps earliest tie
            best_sum, best_start, best_end = current_sum, current_start, i
    return best_sum, best_start, best_end