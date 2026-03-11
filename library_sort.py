#!/usr/bin/env python3
"""Library sort — gapped insertion sort with rebalancing."""
import sys, random
def library_sort(arr):
    if len(arr) <= 1: return arr
    result = [None] * (len(arr) * 3)
    result[len(result)//2] = arr[0]
    filled = 1
    for x in arr[1:]:
        # Binary search in gaps
        lo, hi = 0, len(result)-1
        while lo <= hi:
            mid = (lo+hi)//2
            if result[mid] is None:
                # Find nearest non-None
                l, r = mid, mid
                while l >= lo and result[l] is None: l -= 1
                while r <= hi and result[r] is None: r += 1
                if l >= lo and result[l] is not None:
                    if result[l] <= x: lo = l + 1
                    else: hi = l - 1
                elif r <= hi and result[r] is not None:
                    if result[r] <= x: lo = r + 1
                    else: hi = r - 1
                else: break
            elif result[mid] <= x: lo = mid + 1
            else: hi = mid - 1
        # Insert at lo
        if lo < len(result):
            if result[lo] is not None:
                # Shift right
                j = lo
                while j < len(result) and result[j] is not None: j += 1
                if j < len(result):
                    while j > lo: result[j] = result[j-1]; j -= 1
            result[lo] = x; filled += 1
    return [x for x in result if x is not None]
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*5), n)
    result = library_sort(arr)
    print(f"Sorted {n} items: {result[:15]}")
    print(f"Correct: {result == sorted(arr)}")
