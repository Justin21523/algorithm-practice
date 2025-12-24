"""
合併排序深入分析（Merge Sort In-Depth Analysis）

本模組涵蓋：
1. Merge Sort 各種實作版本
2. 逆序對計算
3. 遞迴樹視覺化
4. 效能分析與優化

學習重點：
1. 理解分治法的三步驟
2. 分析遞迴式 T(n) = 2T(n/2) + n
3. 掌握逆序對計算的技巧
"""

from typing import List, Tuple
import random
import time


# ============================================================
# Merge Sort 基本實作
# ============================================================

def merge_sort(arr: List[int]) -> List[int]:
    """
    合併排序（Top-Down Recursive）

    時間複雜度：O(n log n)
    空間複雜度：O(n)
    穩定性：穩定
    """
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2

    # Divide & Conquer
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Combine
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """合併兩個已排序的陣列"""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= 保持穩定性
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort_inplace(arr: List[int], left: int = 0, right: int = None):
    """
    原地合併排序（減少複製）

    使用輔助陣列，但直接在原陣列上操作
    """
    if right is None:
        right = len(arr) - 1

    if left < right:
        mid = (left + right) // 2
        merge_sort_inplace(arr, left, mid)
        merge_sort_inplace(arr, mid + 1, right)
        merge_inplace(arr, left, mid, right)


def merge_inplace(arr: List[int], left: int, mid: int, right: int):
    """原地合併"""
    # 複製到輔助陣列
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]

    i = j = 0
    k = left

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1

    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1

    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1


def merge_sort_bottom_up(arr: List[int]) -> List[int]:
    """
    合併排序（Bottom-Up Iterative）

    從大小 1 的子陣列開始，逐步合併
    避免遞迴開銷
    """
    arr = arr.copy()
    n = len(arr)
    size = 1

    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)

            if mid < right:
                merge_inplace(arr, left, mid, right)

        size *= 2

    return arr


# ============================================================
# 帶統計的 Merge Sort
# ============================================================

def merge_sort_with_stats(arr: List[int]) -> Tuple[List[int], dict]:
    """
    Merge Sort 帶詳細統計

    回傳：(排序結果, 統計資訊)
    """
    stats = {
        'comparisons': 0,
        'merges': 0,
        'recursion_depth': 0,
        'max_depth': 0
    }

    def sort_recursive(arr, depth):
        stats['recursion_depth'] = depth
        stats['max_depth'] = max(stats['max_depth'], depth)

        if len(arr) <= 1:
            return arr.copy()

        mid = len(arr) // 2
        left = sort_recursive(arr[:mid], depth + 1)
        right = sort_recursive(arr[mid:], depth + 1)

        return merge_with_count(left, right, stats)

    result = sort_recursive(arr, 0)
    return result, stats


def merge_with_count(left: List[int], right: List[int], stats: dict) -> List[int]:
    """合併並計數"""
    result = []
    i = j = 0
    stats['merges'] += 1

    while i < len(left) and j < len(right):
        stats['comparisons'] += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ============================================================
# 逆序對計算（Inversion Count）
# ============================================================

def count_inversions(arr: List[int]) -> Tuple[List[int], int]:
    """
    計算逆序對數量

    逆序對定義：i < j 但 arr[i] > arr[j]

    時間複雜度：O(n log n)

    範例：
    [2, 4, 1, 3, 5] 的逆序對：
    (2,1), (4,1), (4,3) → 共 3 對
    """
    if len(arr) <= 1:
        return arr.copy(), 0

    mid = len(arr) // 2

    left, left_inv = count_inversions(arr[:mid])
    right, right_inv = count_inversions(arr[mid:])
    merged, split_inv = merge_and_count(left, right)

    return merged, left_inv + right_inv + split_inv


def merge_and_count(left: List[int], right: List[int]) -> Tuple[List[int], int]:
    """
    合併並計算跨越中點的逆序對

    關鍵觀察：當 right[j] 被放入結果時，
    left[i:] 中的所有元素都與 right[j] 形成逆序對
    """
    result = []
    inversions = 0
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            inversions += len(left) - i  # 關鍵！
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result, inversions


def count_inversions_naive(arr: List[int]) -> int:
    """暴力法計算逆序對（用於驗證）O(n²)"""
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                count += 1
    return count


# ============================================================
# 遞迴樹視覺化
# ============================================================

def visualize_recursion_tree(n: int):
    """
    視覺化 Merge Sort 的遞迴樹

    T(n) = 2T(n/2) + n
    """
    print(f"\n合併排序遞迴樹（n = {n}）")
    print("=" * 60)
    print("\n每層的工作量分析：")
    print("-" * 60)
    print(f"{'層次':^8} {'子問題數':^12} {'每個大小':^12} {'該層總工作':^12}")
    print("-" * 60)

    level = 0
    current_size = n
    total_work = 0

    while current_size >= 1:
        num_subproblems = 2 ** level
        level_work = num_subproblems * current_size

        # 防止浮點數問題
        if current_size < 1:
            break

        total_work += level_work

        print(f"{level:^8} {num_subproblems:^12} {current_size:^12.0f} {level_work:^12.0f}")

        level += 1
        current_size = current_size / 2

        if level > 20:  # 安全限制
            break

    print("-" * 60)
    print(f"總工作量：{total_work:.0f}")
    print(f"層數：{level}")
    print(f"理論 n log n：{n * (n.bit_length() if n > 0 else 1):.0f}")


def trace_merge_sort(arr: List[int], depth: int = 0) -> List[str]:
    """追蹤 Merge Sort 的執行過程"""
    indent = "  " * depth
    traces = []

    traces.append(f"{indent}merge_sort({arr})")

    if len(arr) <= 1:
        traces.append(f"{indent}→ return {arr}")
        return traces

    mid = len(arr) // 2
    left_arr = arr[:mid]
    right_arr = arr[mid:]

    traces.append(f"{indent}split into {left_arr} and {right_arr}")

    # 遞迴左半部
    left_traces = trace_merge_sort(left_arr, depth + 1)
    traces.extend(left_traces)

    # 遞迴右半部
    right_traces = trace_merge_sort(right_arr, depth + 1)
    traces.extend(right_traces)

    # 合併
    left_sorted = merge_sort(left_arr)
    right_sorted = merge_sort(right_arr)
    merged = merge(left_sorted, right_sorted)

    traces.append(f"{indent}merge {left_sorted} + {right_sorted} → {merged}")

    return traces


# ============================================================
# 優化版本
# ============================================================

def merge_sort_optimized(arr: List[int], threshold: int = 16) -> List[int]:
    """
    優化版 Merge Sort

    優化策略：
    1. 小規模使用 Insertion Sort
    2. 檢查是否已排序避免不必要合併
    """
    def insertion_sort(arr):
        arr = arr.copy()
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

    def sort_recursive(arr):
        if len(arr) <= threshold:
            return insertion_sort(arr)

        mid = len(arr) // 2
        left = sort_recursive(arr[:mid])
        right = sort_recursive(arr[mid:])

        # 如果左邊最大 <= 右邊最小，已經有序
        if left[-1] <= right[0]:
            return left + right

        return merge(left, right)

    return sort_recursive(arr)


# ============================================================
# 展示函數
# ============================================================

def demo_basic_merge_sort():
    """展示基本 Merge Sort"""
    print("=" * 70)
    print("合併排序基本展示（Basic Merge Sort Demo）")
    print("=" * 70)

    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"\n原始陣列：{arr}")

    # 追蹤執行過程
    traces = trace_merge_sort(arr)
    print("\n執行過程：")
    for trace in traces[:20]:  # 限制輸出
        print(trace)

    result = merge_sort(arr)
    print(f"\n排序結果：{result}")


def demo_inversion_count():
    """展示逆序對計算"""
    print("\n" + "=" * 70)
    print("逆序對計算（Inversion Count）")
    print("=" * 70)

    test_cases = [
        [1, 2, 3, 4, 5],      # 已排序，0 個逆序對
        [5, 4, 3, 2, 1],      # 逆序，最多逆序對
        [2, 4, 1, 3, 5],      # 部分逆序
        [1, 3, 5, 2, 4, 6],   # 交錯
    ]

    for arr in test_cases:
        _, count = count_inversions(arr)
        naive_count = count_inversions_naive(arr)
        max_inv = len(arr) * (len(arr) - 1) // 2

        print(f"\n陣列：{arr}")
        print(f"逆序對數量：{count}")
        print(f"驗證（暴力法）：{naive_count}")
        print(f"最大可能：{max_inv}")

        # 列出具體的逆序對
        if len(arr) <= 6:
            pairs = []
            for i in range(len(arr)):
                for j in range(i + 1, len(arr)):
                    if arr[i] > arr[j]:
                        pairs.append(f"({arr[i]},{arr[j]})")
            print(f"具體逆序對：{', '.join(pairs) if pairs else '無'}")


def demo_recursion_tree():
    """展示遞迴樹"""
    print("\n" + "=" * 70)
    print("遞迴樹分析（Recursion Tree Analysis）")
    print("=" * 70)

    for n in [8, 16, 32]:
        visualize_recursion_tree(n)


def demo_performance():
    """展示效能分析"""
    print("\n" + "=" * 70)
    print("Merge Sort 效能分析")
    print("=" * 70)

    print("\n【統計資訊】")
    print("-" * 60)

    for n in [100, 1000, 10000]:
        arr = [random.randint(0, 10000) for _ in range(n)]

        result, stats = merge_sort_with_stats(arr)

        theoretical_comparisons = n * (n.bit_length() - 1)  # n log n 近似

        print(f"\nn = {n}:")
        print(f"  比較次數：{stats['comparisons']}")
        print(f"  理論 n log n：≈ {theoretical_comparisons}")
        print(f"  合併次數：{stats['merges']}")
        print(f"  最大遞迴深度：{stats['max_depth']}")

    print("\n【各版本效能比較】")
    print("-" * 60)

    n = 10000
    arr = [random.randint(0, 10000) for _ in range(n)]

    versions = [
        (merge_sort, "Top-Down Recursive"),
        (merge_sort_bottom_up, "Bottom-Up Iterative"),
        (merge_sort_optimized, "Optimized (hybrid)"),
        (sorted, "Python built-in"),
    ]

    print(f"\nn = {n}:")
    for func, name in versions:
        start = time.time()
        result = func(arr.copy())
        elapsed = time.time() - start
        print(f"  {name:<25}: {elapsed:.4f}s")


def demo_stability():
    """展示穩定性"""
    print("\n" + "=" * 70)
    print("排序穩定性展示（Stability Demo）")
    print("=" * 70)

    # 使用 (值, 原始索引) 追蹤
    arr = [(3, 'a'), (1, 'b'), (2, 'c'), (3, 'd'), (1, 'e'), (2, 'f')]

    print(f"\n原始陣列：{arr}")

    # 提取值進行排序，保留原始資訊
    values = [x[0] for x in arr]
    sorted_indices = []

    def stable_merge_sort(arr, indices):
        if len(arr) <= 1:
            return arr, indices

        mid = len(arr) // 2

        left, left_idx = stable_merge_sort(arr[:mid], indices[:mid])
        right, right_idx = stable_merge_sort(arr[mid:], indices[mid:])

        result = []
        result_idx = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:  # <= 保持穩定性
                result.append(left[i])
                result_idx.append(left_idx[i])
                i += 1
            else:
                result.append(right[j])
                result_idx.append(right_idx[j])
                j += 1

        result.extend(left[i:])
        result_idx.extend(left_idx[i:])
        result.extend(right[j:])
        result_idx.extend(right_idx[j:])

        return result, result_idx

    values = [x[0] for x in arr]
    indices = list(range(len(arr)))

    sorted_values, sorted_indices = stable_merge_sort(values, indices)

    print("\n排序後（顯示原始索引）：")
    sorted_result = [(sorted_values[i], arr[sorted_indices[i]][1]) for i in range(len(arr))]
    print(f"  {sorted_result}")

    print("\n觀察：")
    print("  - 值為 1 的元素：b(原索引1) 在 e(原索引4) 之前 ✓")
    print("  - 值為 2 的元素：c(原索引2) 在 f(原索引5) 之前 ✓")
    print("  - 值為 3 的元素：a(原索引0) 在 d(原索引3) 之前 ✓")
    print("  → Merge Sort 是穩定排序！")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    demo_basic_merge_sort()
    demo_inversion_count()
    demo_recursion_tree()
    demo_performance()
    demo_stability()

    # 正確性驗證
    print("\n" + "=" * 70)
    print("正確性驗證")
    print("=" * 70)

    for _ in range(10):
        arr = [random.randint(0, 1000) for _ in range(100)]
        expected = sorted(arr)

        assert merge_sort(arr) == expected, "Top-down failed"
        assert merge_sort_bottom_up(arr) == expected, "Bottom-up failed"
        assert merge_sort_optimized(arr) == expected, "Optimized failed"

        _, inv_count = count_inversions(arr)
        assert inv_count == count_inversions_naive(arr), "Inversion count failed"

    print("✓ 所有測試通過！")
