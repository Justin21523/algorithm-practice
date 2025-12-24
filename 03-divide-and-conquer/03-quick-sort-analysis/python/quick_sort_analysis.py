"""
快速排序分析（Quick Sort Analysis）

本模組展示 Quick Sort 的各種實作與深入分析：
1. Lomuto Partition vs Hoare Partition
2. 隨機化 Quick Sort
3. 三路分割（Dutch National Flag）
4. 尾遞迴優化
5. 效能比較與視覺化

學習重點：
1. 理解不同 partition 策略的差異
2. 分析平均、最壞、最佳情況
3. 掌握優化技巧
"""

import random
import time
import sys
from typing import List, Tuple, Callable

# 增加遞迴限制以處理較大資料
sys.setrecursionlimit(20000)


# ============================================================
# Lomuto Partition（CLRS 版本）
# ============================================================

def lomuto_partition(arr: List[int], low: int, high: int) -> int:
    """
    Lomuto 分割法

    策略：選擇最後一個元素作為 pivot
    維護指標 i：小於等於 pivot 的區域右邊界

    時間複雜度：O(n)
    比較次數：n - 1
    """
    pivot = arr[high]
    i = low - 1  # 小於等於 pivot 區域的右邊界

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # 將 pivot 放到正確位置
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_lomuto(arr: List[int], low: int, high: int) -> None:
    """使用 Lomuto partition 的 Quick Sort"""
    if low < high:
        p = lomuto_partition(arr, low, high)
        quicksort_lomuto(arr, low, p - 1)
        quicksort_lomuto(arr, p + 1, high)


# ============================================================
# Hoare Partition（原始版本）
# ============================================================

def hoare_partition(arr: List[int], low: int, high: int) -> int:
    """
    Hoare 分割法（原始版本）

    策略：選擇第一個元素作為 pivot
    使用兩個指標從兩端向中間移動

    優點：平均交換次數較少（約 Lomuto 的 1/3）
    注意：回傳的位置不是 pivot 的最終位置
    """
    pivot = arr[low]
    i = low - 1
    j = high + 1

    while True:
        # 從左找第一個 >= pivot 的元素
        while True:
            i += 1
            if arr[i] >= pivot:
                break

        # 從右找第一個 <= pivot 的元素
        while True:
            j -= 1
            if arr[j] <= pivot:
                break

        if i >= j:
            return j

        arr[i], arr[j] = arr[j], arr[i]


def quicksort_hoare(arr: List[int], low: int, high: int) -> None:
    """使用 Hoare partition 的 Quick Sort"""
    if low < high:
        p = hoare_partition(arr, low, high)
        quicksort_hoare(arr, low, p)
        quicksort_hoare(arr, p + 1, high)


# ============================================================
# 隨機化 Quick Sort
# ============================================================

def randomized_partition(arr: List[int], low: int, high: int) -> int:
    """
    隨機化分割

    隨機選擇一個元素作為 pivot，與最後一個元素交換
    然後使用 Lomuto partition

    優點：消除最壞情況的確定性，期望時間 O(n log n)
    """
    pivot_idx = random.randint(low, high)
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    return lomuto_partition(arr, low, high)


def quicksort_randomized(arr: List[int], low: int, high: int) -> None:
    """隨機化 Quick Sort"""
    if low < high:
        p = randomized_partition(arr, low, high)
        quicksort_randomized(arr, low, p - 1)
        quicksort_randomized(arr, p + 1, high)


# ============================================================
# Median-of-Three
# ============================================================

def median_of_three_partition(arr: List[int], low: int, high: int) -> int:
    """
    Median-of-Three 分割

    選擇 first, middle, last 三者的中位數作為 pivot
    這是很多實務實作採用的方法
    """
    mid = (low + high) // 2

    # 將三個元素排序
    if arr[low] > arr[mid]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[low] > arr[high]:
        arr[low], arr[high] = arr[high], arr[low]
    if arr[mid] > arr[high]:
        arr[mid], arr[high] = arr[high], arr[mid]

    # 現在 arr[mid] 是中位數，將其與 arr[high-1] 交換
    # 然後對 arr[low+1..high-1] 進行 partition
    arr[mid], arr[high] = arr[high], arr[mid]

    return lomuto_partition(arr, low, high)


def quicksort_median_of_three(arr: List[int], low: int, high: int) -> None:
    """使用 Median-of-Three 的 Quick Sort"""
    if low < high:
        if high - low < 3:
            # 太小就直接用 Lomuto
            p = lomuto_partition(arr, low, high)
        else:
            p = median_of_three_partition(arr, low, high)
        quicksort_median_of_three(arr, low, p - 1)
        quicksort_median_of_three(arr, p + 1, high)


# ============================================================
# 三路分割（Dutch National Flag）
# ============================================================

def three_way_partition(arr: List[int], low: int, high: int) -> Tuple[int, int]:
    """
    Dutch National Flag Algorithm（三路分割）

    將陣列分成三部分：
    - arr[low..lt-1]: < pivot
    - arr[lt..gt]: = pivot
    - arr[gt+1..high]: > pivot

    特別適合處理大量重複元素
    """
    pivot = arr[low]
    lt = low      # 小於 pivot 的區域右邊界
    gt = high     # 大於 pivot 的區域左邊界
    i = low       # 當前掃描位置

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[gt], arr[i] = arr[i], arr[gt]
            gt -= 1
            # 注意：i 不增加，因為交換來的元素還沒檢查
        else:
            i += 1

    return lt, gt


def quicksort_3way(arr: List[int], low: int, high: int) -> None:
    """三路分割 Quick Sort"""
    if low < high:
        lt, gt = three_way_partition(arr, low, high)
        quicksort_3way(arr, low, lt - 1)
        quicksort_3way(arr, gt + 1, high)


# ============================================================
# 尾遞迴優化
# ============================================================

def quicksort_tail_optimized(arr: List[int], low: int, high: int) -> None:
    """
    尾遞迴優化 Quick Sort

    策略：總是先遞迴處理較小的子陣列
    較大的子陣列用迴圈處理（轉換尾遞迴）

    效果：保證遞迴深度 <= O(log n)
    """
    while low < high:
        p = randomized_partition(arr, low, high)

        # 判斷哪邊較小
        if p - low < high - p:
            # 左邊較小，遞迴處理左邊
            quicksort_tail_optimized(arr, low, p - 1)
            low = p + 1  # 用迴圈處理右邊
        else:
            # 右邊較小，遞迴處理右邊
            quicksort_tail_optimized(arr, p + 1, high)
            high = p - 1  # 用迴圈處理左邊


# ============================================================
# 混合排序（小陣列用 Insertion Sort）
# ============================================================

def insertion_sort_range(arr: List[int], low: int, high: int) -> None:
    """對 arr[low..high] 進行 Insertion Sort"""
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1
        while j >= low and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def quicksort_hybrid(arr: List[int], low: int, high: int, threshold: int = 16) -> None:
    """
    混合 Quick Sort

    當子陣列大小 < threshold 時，使用 Insertion Sort
    這是很多實務實作的做法
    """
    if high - low < threshold:
        insertion_sort_range(arr, low, high)
    elif low < high:
        p = randomized_partition(arr, low, high)
        quicksort_hybrid(arr, low, p - 1, threshold)
        quicksort_hybrid(arr, p + 1, high, threshold)


# ============================================================
# 比較次數追蹤
# ============================================================

class ComparisonCounter:
    """追蹤比較次數的工具類別"""
    def __init__(self):
        self.count = 0

    def reset(self):
        self.count = 0

    def compare(self, a, b) -> bool:
        self.count += 1
        return a <= b


def partition_with_count(arr: List[int], low: int, high: int,
                         counter: ComparisonCounter) -> int:
    """帶計數的 Lomuto partition"""
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        counter.compare(arr[j], pivot)  # 計數
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_with_count(arr: List[int], low: int, high: int,
                         counter: ComparisonCounter) -> None:
    """帶計數的 Quick Sort"""
    if low < high:
        # 隨機化
        pivot_idx = random.randint(low, high)
        arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]

        p = partition_with_count(arr, low, high, counter)
        quicksort_with_count(arr, low, p - 1, counter)
        quicksort_with_count(arr, p + 1, high, counter)


# ============================================================
# 視覺化 Partition 過程
# ============================================================

def visualize_partition(arr: List[int]) -> None:
    """視覺化展示 Lomuto Partition 過程"""
    print("\n" + "=" * 60)
    print("Lomuto Partition 視覺化")
    print("=" * 60)

    arr = arr.copy()
    n = len(arr)
    pivot = arr[n - 1]

    print(f"\n初始陣列：{arr}")
    print(f"Pivot = {pivot}（最後一個元素）")
    print("\n分割過程：")
    print("-" * 60)

    i = -1

    for j in range(n - 1):
        comparison = f"arr[{j}]={arr[j]} vs pivot={pivot}"

        if arr[j] <= pivot:
            i += 1
            if i != j:
                arr[i], arr[j] = arr[j], arr[i]
                action = f"swap arr[{i}] 與 arr[{j}]"
            else:
                action = "不需交換（i == j）"
            print(f"j={j}: {comparison} -> <=, i={i}, {action}")
        else:
            print(f"j={j}: {comparison} -> >, 不動")

        # 顯示當前狀態
        state = arr.copy()
        print(f"       狀態：{state}")
        print(f"       i={i}, 小於區=[0..{i}], 大於區=[{i+1}..{j}]")
        print()

    # 最後將 pivot 放到正確位置
    arr[i + 1], arr[n - 1] = arr[n - 1], arr[i + 1]
    print(f"最後：swap arr[{i+1}] 與 arr[{n-1}]（pivot）")
    print(f"結果：{arr}")
    print(f"Pivot 最終位置：{i + 1}")


# ============================================================
# 展示函數
# ============================================================

def demo_partition_comparison():
    """比較不同 Partition 策略"""
    print("=" * 70)
    print("Partition 策略比較")
    print("=" * 70)

    original = [3, 7, 8, 5, 2, 1, 9, 5, 4]

    print(f"\n原始陣列：{original}")
    print("-" * 50)

    # Lomuto
    arr1 = original.copy()
    p1 = lomuto_partition(arr1, 0, len(arr1) - 1)
    print(f"Lomuto Partition：")
    print(f"  結果：{arr1}")
    print(f"  Pivot 位置：{p1}，值 = {arr1[p1]}")

    # Hoare
    arr2 = original.copy()
    p2 = hoare_partition(arr2, 0, len(arr2) - 1)
    print(f"\nHoare Partition：")
    print(f"  結果：{arr2}")
    print(f"  分割點：{p2}")
    print(f"  注意：Hoare 回傳的不是 pivot 的最終位置")

    # Three-way
    arr3 = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]  # 有重複元素
    print(f"\n三路分割（有重複元素）：")
    print(f"  原始：{arr3}")
    lt, gt = three_way_partition(arr3, 0, len(arr3) - 1)
    print(f"  結果：{arr3}")
    print(f"  lt={lt}, gt={gt}")
    print(f"  < pivot: {arr3[:lt]}")
    print(f"  = pivot: {arr3[lt:gt+1]}")
    print(f"  > pivot: {arr3[gt+1:]}")


def demo_quicksort_versions():
    """展示各版本 Quick Sort"""
    print("\n" + "=" * 70)
    print("Quick Sort 各版本展示")
    print("=" * 70)

    original = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30]

    versions = [
        ("Lomuto", quicksort_lomuto),
        ("Hoare", quicksort_hoare),
        ("Randomized", quicksort_randomized),
        ("Median-of-Three", quicksort_median_of_three),
        ("Three-Way", quicksort_3way),
        ("Tail-Optimized", quicksort_tail_optimized),
        ("Hybrid", quicksort_hybrid),
    ]

    print(f"\n原始陣列：{original}")
    print("-" * 50)

    for name, sort_func in versions:
        arr = original.copy()
        sort_func(arr, 0, len(arr) - 1)
        print(f"{name:20}: {arr}")


def demo_comparison_count():
    """分析比較次數"""
    print("\n" + "=" * 70)
    print("Quick Sort 比較次數分析")
    print("=" * 70)

    print("\n理論值：")
    print("  最佳情況：約 n log n")
    print("  平均情況：約 1.39 n log n")
    print("  最壞情況：n(n-1)/2 = O(n²)")

    print("\n實際測量（隨機資料，取 10 次平均）：")
    print("-" * 60)
    print(f"{'n':^8} {'理論(nlogn)':^15} {'實際平均':^12} {'比值':^10}")
    print("-" * 60)

    counter = ComparisonCounter()

    for n in [100, 500, 1000, 2000, 5000]:
        import math
        theoretical = n * math.log2(n)

        counts = []
        for _ in range(10):
            arr = list(range(n))
            random.shuffle(arr)
            counter.reset()
            quicksort_with_count(arr, 0, len(arr) - 1, counter)
            counts.append(counter.count)

        avg_count = sum(counts) / len(counts)
        ratio = avg_count / theoretical

        print(f"{n:^8} {theoretical:^15.0f} {avg_count:^12.0f} {ratio:^10.2f}")

    print("-" * 60)
    print("觀察：實際比較次數約為 1.3-1.4 × n log n（符合理論）")


def demo_worst_case():
    """展示最壞情況"""
    print("\n" + "=" * 70)
    print("Quick Sort 最壞情況分析")
    print("=" * 70)

    print("\n最壞情況發生時機：")
    print("  1. 已排序陣列 + 選最後元素為 pivot")
    print("  2. 逆序陣列 + 選最後元素為 pivot")
    print("  3. 每次都選到最大或最小元素")

    print("\n比較不同策略處理已排序資料：")
    print("-" * 60)

    # 使用較小的 n 避免堆疊溢位
    n = 500
    sorted_arr = list(range(n))

    # 標準 Lomuto（會很慢）
    print(f"\nn = {n}，已排序資料")

    # 隨機化版本
    arr1 = sorted_arr.copy()
    start = time.perf_counter()
    quicksort_randomized(arr1, 0, len(arr1) - 1)
    time1 = time.perf_counter() - start
    print(f"隨機化 Quick Sort：{time1*1000:.2f} ms")

    # 三路分割
    arr2 = sorted_arr.copy()
    start = time.perf_counter()
    quicksort_3way(arr2, 0, len(arr2) - 1)
    time2 = time.perf_counter() - start
    print(f"三路分割 Quick Sort：{time2*1000:.2f} ms")

    # 混合版本
    arr3 = sorted_arr.copy()
    start = time.perf_counter()
    quicksort_hybrid(arr3, 0, len(arr3) - 1)
    time3 = time.perf_counter() - start
    print(f"混合 Quick Sort：{time3*1000:.2f} ms")

    print("\n結論：隨機化和混合策略能有效避免最壞情況")


def demo_duplicate_handling():
    """展示處理重複元素"""
    print("\n" + "=" * 70)
    print("重複元素處理比較")
    print("=" * 70)

    # 大量重複元素
    n = 1000
    arr_few_unique = [random.randint(1, 10) for _ in range(n)]

    print(f"\n陣列大小：{n}，只有 10 種不同值")
    print("-" * 50)

    # 標準版本
    arr1 = arr_few_unique.copy()
    start = time.perf_counter()
    quicksort_randomized(arr1, 0, len(arr1) - 1)
    time1 = time.perf_counter() - start
    print(f"標準隨機化：{time1*1000:.3f} ms")

    # 三路分割
    arr2 = arr_few_unique.copy()
    start = time.perf_counter()
    quicksort_3way(arr2, 0, len(arr2) - 1)
    time2 = time.perf_counter() - start
    print(f"三路分割：{time2*1000:.3f} ms")

    # 極端情況：全部相同
    arr_same = [5] * n

    print(f"\n全部相同元素（{n} 個 5）：")

    arr3 = arr_same.copy()
    start = time.perf_counter()
    quicksort_3way(arr3, 0, len(arr3) - 1)
    time3 = time.perf_counter() - start
    print(f"三路分割：{time3*1000:.3f} ms（接近 O(n)）")


def demo_performance_comparison():
    """效能比較"""
    print("\n" + "=" * 70)
    print("Quick Sort 版本效能比較")
    print("=" * 70)

    print("\n測試環境：隨機資料，取 5 次平均")
    print("-" * 70)

    versions = [
        ("Randomized", quicksort_randomized),
        ("Three-Way", quicksort_3way),
        ("Tail-Optimized", quicksort_tail_optimized),
        ("Hybrid", quicksort_hybrid),
    ]

    header = f"{'n':^8}"
    for name, _ in versions:
        header += f" {name:^15}"
    print(header)
    print("-" * 70)

    for n in [1000, 5000, 10000, 20000]:
        row = f"{n:^8}"

        for name, sort_func in versions:
            times = []
            for _ in range(5):
                arr = list(range(n))
                random.shuffle(arr)
                start = time.perf_counter()
                sort_func(arr, 0, len(arr) - 1)
                times.append(time.perf_counter() - start)

            avg_time = sum(times) / len(times) * 1000  # ms
            row += f" {avg_time:^15.2f}"

        print(row)

    print("-" * 70)
    print("單位：毫秒 (ms)")


def demo_recursion_depth():
    """展示遞迴深度"""
    print("\n" + "=" * 70)
    print("遞迴深度分析")
    print("=" * 70)

    class DepthTracker:
        def __init__(self):
            self.max_depth = 0
            self.current_depth = 0

        def enter(self):
            self.current_depth += 1
            self.max_depth = max(self.max_depth, self.current_depth)

        def leave(self):
            self.current_depth -= 1

        def reset(self):
            self.max_depth = 0
            self.current_depth = 0

    def quicksort_depth_track(arr, low, high, tracker, randomize=True):
        tracker.enter()
        if low < high:
            if randomize:
                pivot_idx = random.randint(low, high)
                arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
            p = lomuto_partition(arr, low, high)
            quicksort_depth_track(arr, low, p - 1, tracker, randomize)
            quicksort_depth_track(arr, p + 1, high, tracker, randomize)
        tracker.leave()

    tracker = DepthTracker()

    print("\n隨機化 Quick Sort 的遞迴深度：")
    print("-" * 50)
    print(f"{'n':^10} {'理論 O(log n)':^15} {'實際最大深度':^15}")
    print("-" * 50)

    import math
    for n in [100, 500, 1000, 5000, 10000]:
        depths = []
        for _ in range(10):
            arr = list(range(n))
            random.shuffle(arr)
            tracker.reset()
            quicksort_depth_track(arr, 0, len(arr) - 1, tracker)
            depths.append(tracker.max_depth)

        avg_depth = sum(depths) / len(depths)
        theoretical = math.log2(n)

        print(f"{n:^10} {theoretical:^15.1f} {avg_depth:^15.1f}")

    print("-" * 50)
    print("觀察：實際深度約為 2-3 × log n")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 視覺化 partition 過程
    visualize_partition([3, 7, 8, 5, 2, 1, 9, 5, 4])

    # 比較不同 partition 策略
    demo_partition_comparison()

    # 展示各版本 Quick Sort
    demo_quicksort_versions()

    # 比較次數分析
    demo_comparison_count()

    # 最壞情況分析
    demo_worst_case()

    # 重複元素處理
    demo_duplicate_handling()

    # 效能比較
    demo_performance_comparison()

    # 遞迴深度分析
    demo_recursion_depth()
