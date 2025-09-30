# benchmark_sorts.py
import random
import time
from typing import List, Callable, Dict

# ---------- Sorting algorithms ----------

def bubble_sort(a: List[int]) -> List[int]:
    arr = a[:]  # work on a copy
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def insertion_sort(a: List[int]) -> List[int]:
    arr = a[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def selection_sort(a: List[int]) -> List[int]:
    arr = a[:]
    n = len(arr)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_i]:
                min_i = j
        arr[i], arr[min_i] = arr[min_i], arr[i]
    return arr

def merge_sort(a: List[int]) -> List[int]:
    arr = a[:]  # copy for purity

    def merge(left: List[int], right: List[int]) -> List[int]:
        i = j = 0
        out = []
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out.extend(left[i:])
        out.extend(right[j:])
        return out

    def _ms(x: List[int]) -> List[int]:
        if len(x) <= 1:
            return x
        mid = len(x) // 2
        return merge(_ms(x[:mid]), _ms(x[mid:]))
    return _ms(arr)

def quick_sort(a: List[int]) -> List[int]:
    arr = a[:]

    def _qs(lo: int, hi: int):
        if lo >= hi:
            return
        pivot = arr[(lo + hi) // 2]
        i, j = lo, hi
        while i <= j:
            while arr[i] < pivot: i += 1
            while arr[j] > pivot: j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1; j -= 1
        if lo < j: _qs(lo, j)
        if i < hi: _qs(i, hi)

    _qs(0, len(arr) - 1)
    return arr

def heap_sort(a: List[int]) -> List[int]:
    arr = a[:]

    def heapify(n: int, i: int):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n and arr[l] > arr[largest]:
            largest = l
        if r < n and arr[r] > arr[largest]:
            largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(n, largest)

    n = len(arr)
    # build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    # extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)
    return arr

# Baseline: Python's timsort (built-in)
def python_sorted(a: List[int]) -> List[int]:
    return sorted(a)

# ---------- Benchmark harness ----------

ALGORITHMS: Dict[str, Callable[[List[int]], List[int]]] = {
    "bubble_sort": bubble_sort,
    "insertion_sort": insertion_sort,
    "selection_sort": selection_sort,
    "merge_sort": merge_sort,
    "quick_sort": quick_sort,
    "heap_sort": heap_sort,
    "python_sorted (baseline)": python_sorted,
}

def time_it(func: Callable[[List[int]], List[int]], data: List[int]) -> float:
    start = time.perf_counter()
    out = func(data)
    end = time.perf_counter()
    # correctness check
    assert out == sorted(data), f"{func.__name__} produced incorrect result"
    return (end - start)

def main():
    random.seed(42)  # reproducible
    base = [random.randint(0, 999) for _ in range(25)]
    print(f"Input (25 nums): {base}\n")

    print("Results (lower is faster):")
    for name, func in ALGORITHMS.items():
        elapsed = time_it(func, base)
        # show in microseconds for small inputs, plus ms
        us = elapsed * 1e6
        ms = elapsed * 1e3
        print(f"{name:24s}  {us:8.1f} µs  ({ms:.4f} ms)")

if __name__ == "__main__":
    main()
