"""sorting.py - Phase 2a: sort parcels by deadline (earliest first), ties broken by
higher priority.

Algorithm: MERGE SORT
Why: guaranteed O(n log n) in every case (quick sort degrades to O(n^2) on
already-sorted delivery lists), and it is STABLE so equal-deadline parcels keep
their original order.
"""


def _key(p):
    # smaller tuple = delivered earlier: earliest deadline, then highest priority
    return (p.deadline, -p.priority)


def merge_sort(parcels):
    """Return a new list sorted by (deadline asc, priority desc). O(n log n)."""
    if len(parcels) <= 1:
        return parcels[:]
    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if _key(left[i]) <= _key(right[j]):   # <= keeps the sort stable
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
