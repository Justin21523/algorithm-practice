"""
比較排序演算法（Comparison Sorting Algorithms）

本模組實作四大經典比較排序並進行效能比較：
1. 插入排序（Insertion Sort）
2. 合併排序（Merge Sort）
3. 快速排序（Quick Sort）
4. 堆積排序（Heap Sort）

學習重點：
1. 理解每種排序的核心思想
2. 分析不同情況下的時間複雜度
3. 觀察實際執行時間與理論分析的關係
"""

import time
import random
from typing import List, Callable, Tuple
from dataclasses import dataclass


# ============================================================
# 插入排序（Insertion Sort）
# ============================================================

def insertion_sort(arr: List[int]) -> List[int]:
    """
    插入排序（Insertion Sort）

    核心思想：將元素逐一插入已排序的部分

    時間複雜度：
    - 最佳情況：O(n) - 已排序
    - 平均情況：O(n²)
    - 最壞情況：O(n²) - 逆序

    空間複雜度：O(1)
    穩定性：穩定（Stable）
    """
    arr = arr.copy()
    n = len(arr)

    for i in range(1, n):
        # key 是要插入的元素
        key = arr[i]
        j = i - 1

        # 將大於 key 的元素向右移動
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # 插入 key 到正確位置
        arr[j + 1] = key

    return arr


def insertion_sort_with_stats(arr: List[int]) -> Tuple[List[int], int, int]:
    """插入排序（含統計比較次數與移動次數）"""
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    moves = 0

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                moves += 1
                j -= 1
            else:
                break

        arr[j + 1] = key
        moves += 1

    return arr, comparisons, moves


# ============================================================
# 合併排序（Merge Sort）
# ============================================================

def merge_sort(arr: List[int]) -> List[int]:
    """
    合併排序（Merge Sort）

    核心思想：分治法 - 分割、遞迴排序、合併

    時間複雜度：所有情況 O(n log n)
    空間複雜度：O(n)
    穩定性：穩定（Stable）

    遞迴式：T(n) = 2T(n/2) + O(n)
    """
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2

    # 分割（Divide）
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # 合併（Merge）
    return _merge(left, right)


def _merge(left: List[int], right: List[int]) -> List[int]:
    """合併兩個已排序的陣列"""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        # 使用 <= 保持穩定性
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # 加入剩餘元素
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort_iterative(arr: List[int]) -> List[int]:
    """
    合併排序（迭代版本，Bottom-Up）

    從小的子陣列開始合併，避免遞迴開銷
    """
    arr = arr.copy()
    n = len(arr)

    # 子陣列大小：1, 2, 4, 8, ...
    size = 1
    while size < n:
        # 合併相鄰的子陣列
        for left in range(0, n, 2 * size):
            mid = min(left + size, n)
            right = min(left + 2 * size, n)

            # 原地合併 [left, mid) 和 [mid, right)
            merged = _merge(arr[left:mid], arr[mid:right])
            arr[left:left + len(merged)] = merged

        size *= 2

    return arr


# ============================================================
# 快速排序（Quick Sort）
# ============================================================

def quick_sort(arr: List[int]) -> List[int]:
    """
    快速排序（Quick Sort）

    核心思想：選擇樞紐，分割成小於和大於樞紐的兩部分

    時間複雜度：
    - 最佳/平均：O(n log n)
    - 最壞情況：O(n²) - 已排序且樞紐選最後一個

    空間複雜度：O(log n) - 遞迴堆疊
    穩定性：不穩定（Unstable）
    """
    arr = arr.copy()
    _quick_sort_helper(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_helper(arr: List[int], low: int, high: int):
    """快速排序遞迴輔助函數"""
    if low < high:
        # 分割並取得樞紐位置
        pivot_idx = _partition(arr, low, high)

        # 遞迴排序左右兩部分
        _quick_sort_helper(arr, low, pivot_idx - 1)
        _quick_sort_helper(arr, pivot_idx + 1, high)


def _partition(arr: List[int], low: int, high: int) -> int:
    """
    Lomuto 分割法（Lomuto Partition Scheme）

    選擇最後一個元素作為樞紐
    回傳樞紐的最終位置
    """
    pivot = arr[high]
    i = low - 1  # 小於樞紐區域的邊界

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # 將樞紐放到正確位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort_randomized(arr: List[int]) -> List[int]:
    """
    隨機化快速排序（Randomized Quick Sort）

    隨機選擇樞紐，避免最壞情況
    期望時間複雜度：O(n log n)
    """
    arr = arr.copy()
    _quick_sort_randomized_helper(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_randomized_helper(arr: List[int], low: int, high: int):
    """隨機化快速排序遞迴輔助函數"""
    if low < high:
        # 隨機選擇樞紐並與最後一個元素交換
        rand_idx = random.randint(low, high)
        arr[rand_idx], arr[high] = arr[high], arr[rand_idx]

        pivot_idx = _partition(arr, low, high)

        _quick_sort_randomized_helper(arr, low, pivot_idx - 1)
        _quick_sort_randomized_helper(arr, pivot_idx + 1, high)


def quick_sort_3way(arr: List[int]) -> List[int]:
    """
    三向切分快速排序（3-Way Quick Sort）

    將陣列分成三部分：< pivot, = pivot, > pivot
    適合有大量重複元素的情況

    也稱為 Dutch National Flag Problem 解法
    """
    arr = arr.copy()
    _quick_sort_3way_helper(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_3way_helper(arr: List[int], low: int, high: int):
    """三向切分快速排序遞迴輔助函數"""
    if low >= high:
        return

    # 隨機選擇樞紐
    rand_idx = random.randint(low, high)
    arr[low], arr[rand_idx] = arr[rand_idx], arr[low]

    pivot = arr[low]
    lt = low      # arr[low..lt-1] < pivot
    gt = high     # arr[gt+1..high] > pivot
    i = low + 1   # arr[lt..i-1] = pivot

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[gt], arr[i] = arr[i], arr[gt]
            gt -= 1
        else:
            i += 1

    # 遞迴排序 < pivot 和 > pivot 的部分
    _quick_sort_3way_helper(arr, low, lt - 1)
    _quick_sort_3way_helper(arr, gt + 1, high)


# ============================================================
# 堆積排序（Heap Sort）
# ============================================================

def heap_sort(arr: List[int]) -> List[int]:
    """
    堆積排序（Heap Sort）

    核心思想：建立最大堆，反覆取出最大值

    時間複雜度：所有情況 O(n log n)
    空間複雜度：O(1)（原地排序）
    穩定性：不穩定（Unstable）
    """
    arr = arr.copy()
    n = len(arr)

    # 建立最大堆（Build Max-Heap）- O(n)
    # 從最後一個非葉節點開始向上 heapify
    for i in range(n // 2 - 1, -1, -1):
        _max_heapify(arr, n, i)

    # 依序取出最大值放到陣列末端
    for i in range(n - 1, 0, -1):
        # 交換根節點（最大值）與最後一個元素
        arr[0], arr[i] = arr[i], arr[0]

        # 對縮小的堆進行 heapify
        _max_heapify(arr, i, 0)

    return arr


def _max_heapify(arr: List[int], heap_size: int, i: int):
    """
    最大堆調整（Max-Heapify）

    假設 i 的左右子樹都是最大堆，調整以 i 為根的子樹成為最大堆
    時間複雜度：O(log n)
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # 找出 i、左子、右子中的最大值
    if left < heap_size and arr[left] > arr[largest]:
        largest = left

    if right < heap_size and arr[right] > arr[largest]:
        largest = right

    # 如果最大值不是 i，交換並遞迴
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _max_heapify(arr, heap_size, largest)


# ============================================================
# 效能比較與展示
# ============================================================

@dataclass
class SortResult:
    """排序結果"""
    name: str
    time: float
    correct: bool


def measure_sort(sort_func: Callable, arr: List[int], name: str) -> SortResult:
    """測量排序函數的執行時間"""
    start = time.time()
    result = sort_func(arr)
    elapsed = time.time() - start

    # 驗證正確性
    correct = result == sorted(arr)

    return SortResult(name=name, time=elapsed, correct=correct)


def demo_sorting_steps():
    """展示各排序演算法的執行步驟"""
    print("=" * 70)
    print("排序演算法步驟展示（Sorting Steps Demo）")
    print("=" * 70)

    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"\n原始陣列：{arr}")

    # 插入排序步驟
    print("\n【插入排序（Insertion Sort）】")
    print("-" * 50)
    temp = arr.copy()
    for i in range(1, len(temp)):
        key = temp[i]
        j = i - 1
        while j >= 0 and temp[j] > key:
            temp[j + 1] = temp[j]
            j -= 1
        temp[j + 1] = key
        print(f"第 {i} 輪：{temp}  (插入 {key})")

    # 快速排序步驟（簡化展示）
    print("\n【快速排序（Quick Sort）】")
    print("-" * 50)
    print("選擇最後元素 90 為樞紐")
    print("分割後：[64, 34, 25, 12, 22, 11] | 90 | []")
    print("選擇 11 為樞紐")
    print("分割後：[] | 11 | [34, 25, 12, 22, 64]")
    print("... 遞迴繼續 ...")
    print(f"最終結果：{sorted(arr)}")

    # 合併排序步驟
    print("\n【合併排序（Merge Sort）】")
    print("-" * 50)
    print("分割：[64, 34, 25] | [12, 22, 11, 90]")
    print("分割：[64] [34, 25] | [12, 22] [11, 90]")
    print("分割：[64] [34] [25] | [12] [22] [11] [90]")
    print("合併：[64] [25, 34] | [12, 22] [11, 90]")
    print("合併：[25, 34, 64] | [11, 12, 22, 90]")
    print(f"合併：{sorted(arr)}")


def demo_performance_comparison():
    """比較各排序演算法的效能"""
    print("\n" + "=" * 70)
    print("排序演算法效能比較（Performance Comparison）")
    print("=" * 70)

    algorithms = [
        (insertion_sort, "Insertion Sort"),
        (merge_sort, "Merge Sort"),
        (quick_sort, "Quick Sort"),
        (quick_sort_randomized, "Quick Sort (Randomized)"),
        (heap_sort, "Heap Sort"),
    ]

    # 不同規模測試
    sizes = [100, 1000, 5000]

    print("\n【隨機資料測試】")
    print("-" * 70)
    header = f"{'演算法':<25}" + "".join(f"n={s:<10}" for s in sizes)
    print(header)
    print("-" * 70)

    for sort_func, name in algorithms:
        times = []
        for n in sizes:
            # 跳過 Insertion Sort 在大規模資料
            if name == "Insertion Sort" and n > 1000:
                times.append("skip")
                continue

            arr = [random.randint(0, 10000) for _ in range(n)]
            result = measure_sort(sort_func, arr, name)
            times.append(f"{result.time:.4f}s")

        print(f"{name:<25}" + "".join(f"{t:<10}" for t in times))

    # 特殊情況測試
    print("\n【已排序資料測試（Best/Worst Case）】")
    print("-" * 70)

    n = 1000
    sorted_arr = list(range(n))
    reverse_arr = list(range(n, 0, -1))

    test_cases = [
        ("已排序", sorted_arr),
        ("逆序", reverse_arr),
    ]

    for case_name, arr in test_cases:
        print(f"\n{case_name}資料 (n={n}):")
        for sort_func, name in algorithms:
            if name == "Insertion Sort" and case_name == "逆序":
                print(f"  {name:<25}: 跳過（O(n²) 太慢）")
                continue

            # Quick Sort 非隨機化版本在已排序資料會遞迴過深
            if name == "Quick Sort" and case_name in ["已排序", "逆序"]:
                print(f"  {name:<25}: 跳過（最壞情況 O(n²)）")
                continue

            result = measure_sort(sort_func, arr, name)
            print(f"  {name:<25}: {result.time:.4f}s")


def demo_stability():
    """展示排序穩定性"""
    print("\n" + "=" * 70)
    print("排序穩定性展示（Stability Demo）")
    print("=" * 70)

    # 使用 (值, 原始索引) 來追蹤穩定性
    arr = [(3, 'a'), (1, 'b'), (3, 'c'), (2, 'd'), (3, 'e'), (1, 'f')]

    print(f"\n原始陣列（按第一個元素排序）：")
    print(f"  {arr}")
    print("\n如果排序穩定，相同值的元素應保持原始相對順序：")
    print("  3 的順序應為：a → c → e")
    print("  1 的順序應為：b → f")

    # 用 Python 內建排序（穩定）作為參考
    stable_result = sorted(arr, key=lambda x: x[0])
    print(f"\n穩定排序結果（Python sorted）：")
    print(f"  {stable_result}")

    # 展示各演算法
    print("\n各演算法的穩定性：")
    print("  - Insertion Sort：穩定 ✓")
    print("  - Merge Sort：穩定 ✓（合併時 <= 保持順序）")
    print("  - Quick Sort：不穩定 ✗（交換可能破壞順序）")
    print("  - Heap Sort：不穩定 ✗（堆操作破壞順序）")


def demo_insertion_sort_analysis():
    """詳細分析插入排序"""
    print("\n" + "=" * 70)
    print("插入排序詳細分析（Insertion Sort Analysis）")
    print("=" * 70)

    n = 100

    test_cases = [
        ("已排序", list(range(n))),
        ("逆序", list(range(n, 0, -1))),
        ("隨機", [random.randint(0, 1000) for _ in range(n)]),
    ]

    print(f"\nn = {n}")
    print("-" * 60)
    print(f"{'情況':<10} {'比較次數':<12} {'移動次數':<12} {'時間':<10}")
    print("-" * 60)

    for case_name, arr in test_cases:
        start = time.time()
        _, comparisons, moves = insertion_sort_with_stats(arr)
        elapsed = time.time() - start

        print(f"{case_name:<10} {comparisons:<12} {moves:<12} {elapsed:.6f}s")

    print("-" * 60)
    print("\n理論分析：")
    print(f"  最佳情況（已排序）：比較 ≈ n-1 = {n-1}")
    print(f"  最壞情況（逆序）：比較 ≈ n(n-1)/2 = {n*(n-1)//2}")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 步驟展示
    demo_sorting_steps()

    # 效能比較
    demo_performance_comparison()

    # 穩定性展示
    demo_stability()

    # 插入排序詳細分析
    demo_insertion_sort_analysis()

    # 驗證所有演算法
    print("\n" + "=" * 70)
    print("正確性驗證（Correctness Verification）")
    print("=" * 70)

    test_arr = [random.randint(0, 1000) for _ in range(100)]
    expected = sorted(test_arr)

    algorithms = [
        (insertion_sort, "Insertion Sort"),
        (merge_sort, "Merge Sort"),
        (merge_sort_iterative, "Merge Sort (Iterative)"),
        (quick_sort, "Quick Sort"),
        (quick_sort_randomized, "Quick Sort (Randomized)"),
        (quick_sort_3way, "Quick Sort (3-Way)"),
        (heap_sort, "Heap Sort"),
    ]

    print()
    for sort_func, name in algorithms:
        result = sort_func(test_arr)
        status = "✓ 正確" if result == expected else "✗ 錯誤"
        print(f"  {name:<30}: {status}")
