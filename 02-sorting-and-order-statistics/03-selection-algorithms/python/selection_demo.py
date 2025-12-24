"""
選擇演算法（Selection Algorithms）

本模組實作三種選擇演算法：
1. Quick Select（隨機化選擇）
2. Median of Medians（確定性線性選擇）
3. Heap-based Selection（堆積選擇）

學習重點：
1. 理解選擇問題與排序問題的差異
2. Quick Select 如何達到期望 O(n)
3. Median of Medians 如何保證最壞 O(n)
"""

import random
import time
import heapq
from typing import List


# ============================================================
# Quick Select（隨機化選擇）
# ============================================================

def quick_select(arr: List[int], k: int) -> int:
    """
    Quick Select - 找第 k 小的元素

    核心思想：基於 Quick Sort 的分割，只遞迴需要的那一半

    時間複雜度：
    - 期望：O(n)
    - 最壞：O(n²)

    空間複雜度：O(1) 原地版本，O(n) 複製版本

    參數：
        arr: 輸入陣列
        k: 找第 k 小（1-indexed）

    回傳：第 k 小的元素
    """
    arr = arr.copy()
    return _quick_select(arr, 0, len(arr) - 1, k - 1)


def _quick_select(arr: List[int], left: int, right: int, k: int) -> int:
    """Quick Select 輔助函數（k 是 0-indexed）"""
    if left == right:
        return arr[left]

    # 隨機選擇樞紐
    pivot_idx = random.randint(left, right)
    pivot_idx = _partition(arr, left, right, pivot_idx)

    if k == pivot_idx:
        return arr[k]
    elif k < pivot_idx:
        return _quick_select(arr, left, pivot_idx - 1, k)
    else:
        return _quick_select(arr, pivot_idx + 1, right, k)


def _partition(arr: List[int], left: int, right: int, pivot_idx: int) -> int:
    """
    分割函數（Partition）

    將小於樞紐的放左邊，大於樞紐的放右邊
    回傳樞紐的最終位置
    """
    pivot = arr[pivot_idx]

    # 將樞紐移到最右邊
    arr[pivot_idx], arr[right] = arr[right], arr[pivot_idx]

    store_idx = left
    for i in range(left, right):
        if arr[i] < pivot:
            arr[store_idx], arr[i] = arr[i], arr[store_idx]
            store_idx += 1

    # 將樞紐放到正確位置
    arr[store_idx], arr[right] = arr[right], arr[store_idx]

    return store_idx


def quick_select_iterative(arr: List[int], k: int) -> int:
    """Quick Select 迭代版本"""
    arr = arr.copy()
    left, right = 0, len(arr) - 1
    k = k - 1  # 轉為 0-indexed

    while left < right:
        pivot_idx = random.randint(left, right)
        pivot_idx = _partition(arr, left, right, pivot_idx)

        if k == pivot_idx:
            return arr[k]
        elif k < pivot_idx:
            right = pivot_idx - 1
        else:
            left = pivot_idx + 1

    return arr[left]


# ============================================================
# Median of Medians（中位數的中位數）
# ============================================================

def median_of_medians(arr: List[int], k: int) -> int:
    """
    Median of Medians - 確定性線性選擇

    核心思想：選擇一個「好的」樞紐，保證分割平衡

    時間複雜度：Θ(n)（最壞情況保證）
    空間複雜度：O(n)

    參數：
        arr: 輸入陣列
        k: 找第 k 小（1-indexed）

    回傳：第 k 小的元素
    """
    arr = arr.copy()
    return _median_of_medians(arr, k - 1)


def _median_of_medians(arr: List[int], k: int) -> int:
    """Median of Medians 輔助函數（k 是 0-indexed）"""
    n = len(arr)

    # 基底情況：小於等於 5 個元素，直接排序
    if n <= 5:
        return sorted(arr)[k]

    # 步驟 1：分成 5 個一組
    groups = [arr[i:i+5] for i in range(0, n, 5)]

    # 步驟 2：找每組的中位數
    medians = [sorted(g)[len(g) // 2] for g in groups]

    # 步驟 3：遞迴找中位數的中位數
    pivot = _median_of_medians(medians, len(medians) // 2)

    # 步驟 4：以 pivot 分割
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 步驟 5：遞迴選擇
    if k < len(left):
        return _median_of_medians(left, k)
    elif k < len(left) + len(middle):
        return pivot
    else:
        return _median_of_medians(right, k - len(left) - len(middle))


def median_of_medians_with_trace(arr: List[int], k: int, depth: int = 0) -> tuple:
    """Median of Medians（含執行追蹤）"""
    indent = "  " * depth
    traces = []

    n = len(arr)
    traces.append(f"{indent}陣列大小 = {n}, 找第 {k} 小")

    if n <= 5:
        result = sorted(arr)[k - 1]
        traces.append(f"{indent}基底情況，排序後取得：{result}")
        return result, traces

    # 分組
    groups = [arr[i:i+5] for i in range(0, n, 5)]
    traces.append(f"{indent}分成 {len(groups)} 組")

    # 每組中位數
    medians = [sorted(g)[len(g) // 2] for g in groups]
    traces.append(f"{indent}各組中位數：{medians}")

    # 遞迴找中位數的中位數
    traces.append(f"{indent}遞迴找中位數的中位數...")
    pivot, sub_traces = median_of_medians_with_trace(
        medians, len(medians) // 2 + 1, depth + 1
    )
    traces.extend(sub_traces)
    traces.append(f"{indent}選擇的樞紐：{pivot}")

    # 分割
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    traces.append(f"{indent}分割結果：left={len(left)}, middle={len(middle)}, right={len(right)}")

    # 遞迴
    if k <= len(left):
        traces.append(f"{indent}在左邊繼續找...")
        result, sub_traces = median_of_medians_with_trace(left, k, depth + 1)
    elif k <= len(left) + len(middle):
        traces.append(f"{indent}就是樞紐！")
        result = pivot
    else:
        traces.append(f"{indent}在右邊繼續找...")
        result, sub_traces = median_of_medians_with_trace(
            right, k - len(left) - len(middle), depth + 1
        )
        traces.extend(sub_traces)

    return result, traces


# ============================================================
# Heap-based Selection（堆積選擇）
# ============================================================

def heap_select(arr: List[int], k: int) -> int:
    """
    使用最小堆找第 k 小

    時間複雜度：O(n + k log n)
    - heapify: O(n)
    - pop k 次: O(k log n)

    空間複雜度：O(n)
    """
    heap = arr.copy()
    heapq.heapify(heap)

    for _ in range(k - 1):
        heapq.heappop(heap)

    return heap[0]


def heap_select_kth_largest(arr: List[int], k: int) -> int:
    """
    使用最大堆（負數技巧）找第 k 大

    或者使用大小為 k 的最小堆，效率更高
    """
    # 方法：維護大小為 k 的最小堆
    # 堆頂就是第 k 大
    min_heap = []

    for num in arr:
        if len(min_heap) < k:
            heapq.heappush(min_heap, num)
        elif num > min_heap[0]:
            heapq.heapreplace(min_heap, num)

    return min_heap[0]


# ============================================================
# 展示與比較
# ============================================================

def demo_quick_select():
    """展示 Quick Select"""
    print("=" * 70)
    print("Quick Select 展示")
    print("=" * 70)

    arr = [3, 2, 1, 5, 6, 4]
    print(f"\n陣列：{arr}")
    print(f"排序後：{sorted(arr)}")

    for k in [1, 3, 6]:
        result = quick_select(arr, k)
        print(f"第 {k} 小 = {result}")


def demo_median_of_medians():
    """展示 Median of Medians"""
    print("\n" + "=" * 70)
    print("Median of Medians 展示")
    print("=" * 70)

    # 小範例展示過程
    arr = list(range(1, 26))  # 1 到 25
    random.shuffle(arr)

    print(f"\n陣列（打亂後）：{arr[:10]}... (共 {len(arr)} 個)")
    print(f"排序後：{sorted(arr)[:10]}...")

    k = 13  # 找中位數
    result, traces = median_of_medians_with_trace(arr, k)

    print(f"\n找第 {k} 小的過程：")
    for trace in traces[:15]:  # 只顯示前 15 行
        print(trace)
    if len(traces) > 15:
        print("  ...")

    print(f"\n結果：第 {k} 小 = {result}")
    print(f"驗證：排序後第 {k} 個 = {sorted(arr)[k-1]}")


def demo_performance_comparison():
    """比較各選擇演算法的效能"""
    print("\n" + "=" * 70)
    print("選擇演算法效能比較")
    print("=" * 70)

    algorithms = [
        (lambda a, k: sorted(a)[k-1], "排序法"),
        (quick_select, "Quick Select"),
        (median_of_medians, "Median of Medians"),
        (heap_select, "Heap Select"),
    ]

    print("\n【找中位數】")
    print("-" * 60)

    for n in [1000, 10000, 100000]:
        arr = [random.randint(0, 1000000) for _ in range(n)]
        k = n // 2  # 中位數

        print(f"\nn = {n}:")
        for algo, name in algorithms:
            start = time.time()
            result = algo(arr, k)
            elapsed = time.time() - start
            print(f"  {name:<20}: {elapsed:.4f}s")

    print("\n【找第 1 小（最小值）】")
    print("-" * 60)

    n = 100000
    arr = [random.randint(0, 1000000) for _ in range(n)]

    for algo, name in algorithms:
        start = time.time()
        result = algo(arr, 1)
        elapsed = time.time() - start
        print(f"  {name:<20}: {elapsed:.4f}s, 結果 = {result}")

    print(f"\n驗證：min(arr) = {min(arr)}")


def demo_why_group_of_5():
    """解釋為何分成 5 組"""
    print("\n" + "=" * 70)
    print("為何分成 5 組？（Why Group of 5?）")
    print("=" * 70)

    print("""
假設我們有 n 個元素，分成 n/5 組：

1. 找每組中位數：5 × (n/5) = n 次比較

2. 遞迴找中位數的中位數：T(n/5)

3. 中位數的中位數 pivot 保證：
   - 至少 (1/2) × (n/5) = n/10 個中位數 ≤ pivot
   - 每個這樣的中位數又有 3 個元素 ≤ 它
   - 所以至少 3 × n/10 = 3n/10 個元素 ≤ pivot
   - 同理，至少 3n/10 個元素 ≥ pivot

4. 最壞情況遞迴在 n - 3n/10 = 7n/10 個元素上：T(7n/10)

遞迴式：T(n) = T(n/5) + T(7n/10) + O(n)

因為 1/5 + 7/10 = 2/10 + 7/10 = 9/10 < 1
所以 T(n) = O(n)

如果分成 3 組：
- 1/3 + 2/3 = 1，無法收斂
- 結果是 O(n log n)

如果分成 7 組：
- 1/7 + 5/7 = 6/7 < 1，可以
- 但常數因子比 5 組大
""")


def demo_kth_largest():
    """展示找第 k 大"""
    print("\n" + "=" * 70)
    print("找第 K 大元素（LeetCode 215）")
    print("=" * 70)

    arr = [3, 2, 1, 5, 6, 4]
    k = 2  # 找第 2 大

    print(f"\n陣列：{arr}")
    print(f"排序後（降序）：{sorted(arr, reverse=True)}")

    # 第 k 大 = 第 (n - k + 1) 小
    n = len(arr)
    result = quick_select(arr, n - k + 1)
    print(f"第 {k} 大 = {result}")

    # 使用專門的函數
    result2 = heap_select_kth_largest(arr, k)
    print(f"Heap 方法：第 {k} 大 = {result2}")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    demo_quick_select()
    demo_median_of_medians()
    demo_performance_comparison()
    demo_why_group_of_5()
    demo_kth_largest()

    # 正確性驗證
    print("\n" + "=" * 70)
    print("正確性驗證")
    print("=" * 70)

    for _ in range(10):
        arr = [random.randint(0, 1000) for _ in range(100)]
        k = random.randint(1, 100)

        expected = sorted(arr)[k - 1]
        qs_result = quick_select(arr, k)
        mom_result = median_of_medians(arr, k)
        heap_result = heap_select(arr, k)

        assert qs_result == expected, f"Quick Select 錯誤"
        assert mom_result == expected, f"Median of Medians 錯誤"
        assert heap_result == expected, f"Heap Select 錯誤"

    print("✓ 所有測試通過！")
