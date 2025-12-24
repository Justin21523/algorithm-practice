"""
遞迴關係式範例（Recurrence Relations Examples）

本模組展示各種遞迴演算法的時間複雜度分析，
幫助理解如何從程式碼推導出遞迴式並求解。

學習重點：
1. 識別遞迴式的形式：T(n) = a·T(n/b) + f(n)
2. 使用迭代法展開遞迴式
3. 觀察遞迴樹結構
4. 驗證理論分析與實際執行時間的關係
"""

import time
import functools
from typing import List, Tuple, Dict


# ============================================================
# T(n) = T(n-1) + O(1) → O(n)
# 線性遞減型（Linear Decrement）
# ============================================================

def factorial_recursive(n: int) -> int:
    """
    階乘計算（Factorial - Recursive）

    遞迴式：T(n) = T(n-1) + O(1)

    分析：
    - 每次呼叫做 O(1) 工作（一次乘法）
    - 遞迴深度為 n
    - 總時間：1 + 1 + ... + 1 = n = O(n)

    展開過程：
    T(n) = T(n-1) + 1
         = T(n-2) + 1 + 1
         = T(n-3) + 3
         = ...
         = T(0) + n
         = O(n)
    """
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def sum_recursive(n: int) -> int:
    """
    計算 1 + 2 + ... + n（遞迴版）

    遞迴式：T(n) = T(n-1) + O(1) → O(n)
    """
    if n <= 0:
        return 0
    return n + sum_recursive(n - 1)


# ============================================================
# T(n) = T(n-1) + O(n) → O(n²)
# 線性遞減 + 線性工作量
# ============================================================

def selection_sort_recursive(arr: List[int], start: int = 0) -> List[int]:
    """
    選擇排序（Selection Sort - Recursive）

    遞迴式：T(n) = T(n-1) + O(n)

    分析：
    - 找最小值需要 O(n) 時間
    - 然後對剩餘 n-1 個元素遞迴

    展開過程：
    T(n) = T(n-1) + n
         = T(n-2) + (n-1) + n
         = T(n-3) + (n-2) + (n-1) + n
         = ...
         = 1 + 2 + ... + n
         = n(n+1)/2
         = O(n²)
    """
    if start >= len(arr) - 1:
        return arr

    # 找到 [start, end] 中的最小值索引 - O(n-start)
    min_idx = start
    for i in range(start + 1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i

    # 交換
    arr[start], arr[min_idx] = arr[min_idx], arr[start]

    # 遞迴處理剩餘部分 - T(n-1)
    return selection_sort_recursive(arr, start + 1)


def insertion_sort_recursive(arr: List[int], n: int = None) -> List[int]:
    """
    插入排序（Insertion Sort - Recursive）

    遞迴式：T(n) = T(n-1) + O(n)

    分析：
    - 先排序前 n-1 個元素
    - 再把第 n 個元素插入正確位置（最壞 O(n)）
    """
    if n is None:
        n = len(arr)

    if n <= 1:
        return arr

    # 先排序前 n-1 個 - T(n-1)
    insertion_sort_recursive(arr, n - 1)

    # 插入第 n 個元素 - O(n)
    key = arr[n - 1]
    j = n - 2
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key

    return arr


# ============================================================
# T(n) = T(n/2) + O(1) → O(log n)
# 二分遞減型（Binary Search Pattern）
# ============================================================

def binary_search_recursive(arr: List[int], target: int,
                           left: int = 0, right: int = None) -> int:
    """
    二分搜尋（Binary Search - Recursive）

    遞迴式：T(n) = T(n/2) + O(1)

    分析：
    - 每次比較後，搜尋範圍減半
    - 每次呼叫只做 O(1) 工作

    展開過程：
    T(n) = T(n/2) + 1
         = T(n/4) + 1 + 1
         = T(n/8) + 3
         = ...
         = T(n/2^k) + k

    令 n/2^k = 1，則 k = log₂(n)
    T(n) = T(1) + log n = O(log n)
    """
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = left + (right - left) // 2  # O(1)

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)  # T(n/2)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)   # T(n/2)


def power_recursive(base: int, exp: int) -> int:
    """
    快速冪（Fast Power - Recursive）

    遞迴式：T(n) = T(n/2) + O(1) → O(log n)

    原理：
    - x^n = (x^(n/2))² 若 n 為偶數
    - x^n = x × (x^(n/2))² 若 n 為奇數
    """
    if exp == 0:
        return 1
    if exp == 1:
        return base

    half = power_recursive(base, exp // 2)  # T(n/2)

    if exp % 2 == 0:
        return half * half  # O(1)
    else:
        return base * half * half  # O(1)


# ============================================================
# T(n) = T(n/2) + O(n) → O(n)
# 二分遞減 + 線性工作量
# ============================================================

def find_max_recursive(arr: List[int], left: int = 0, right: int = None) -> int:
    """
    遞迴找最大值（非最優解，用於展示此遞迴式）

    遞迴式：T(n) = T(n/2) + O(n)

    分析（使用主定理 Master Theorem）：
    - a = 1, b = 2, f(n) = n
    - n^(log_b(a)) = n^0 = 1
    - f(n) = n 遠大於 n^0
    - 屬於 Case 3：T(n) = Θ(f(n)) = Θ(n)

    直觀理解：
    - 雖然遞迴深度是 log n
    - 但第一層就做了 O(n) 工作
    - 後續每層工作量減半：n/2, n/4, n/8, ...
    - 總和：n + n/2 + n/4 + ... ≈ 2n = O(n)
    """
    if right is None:
        right = len(arr) - 1

    if left == right:
        return arr[left]

    mid = (left + right) // 2

    # 故意在每層做 O(n) 的工作（遍歷整個範圍）
    _ = sum(1 for i in range(left, right + 1))  # O(n) - 示範用

    # 只遞迴右半部 - T(n/2)
    return find_max_recursive(arr, mid + 1, right)


# ============================================================
# T(n) = 2T(n/2) + O(1) → O(n)
# 兩個子問題 + 常數合併
# ============================================================

def count_nodes_binary_tree(n: int) -> int:
    """
    模擬遍歷完整二元樹的節點計數

    遞迴式：T(n) = 2T(n/2) + O(1)

    分析（使用主定理）：
    - a = 2, b = 2, f(n) = 1
    - n^(log_b(a)) = n^1 = n
    - f(n) = 1 遠小於 n
    - 屬於 Case 1：T(n) = Θ(n^(log_b(a))) = Θ(n)

    直觀理解（遞迴樹）：
    - 深度 log n
    - 最底層有 n 個節點
    - 每個節點做 O(1) 工作
    - 葉節點數量主導複雜度：O(n)
    """
    if n <= 1:
        return 1

    # 兩個子問題 - 2T(n/2)
    left_count = count_nodes_binary_tree(n // 2)
    right_count = count_nodes_binary_tree(n // 2)

    # 合併 - O(1)
    return left_count + right_count + 1


# ============================================================
# T(n) = 2T(n/2) + O(n) → O(n log n)
# 經典分治法（Merge Sort Pattern）
# ============================================================

def merge_sort_recursive(arr: List[int]) -> Tuple[List[int], int]:
    """
    合併排序（Merge Sort）- 回傳排序結果與比較次數

    遞迴式：T(n) = 2T(n/2) + O(n)

    分析（使用主定理）：
    - a = 2, b = 2, f(n) = n
    - n^(log_b(a)) = n^1 = n
    - f(n) = Θ(n^(log_b(a)))
    - 屬於 Case 2：T(n) = Θ(n^(log_b(a)) × log n) = Θ(n log n)

    遞迴樹分析：
    層次 0:         n           → n
    層次 1:     n/2   n/2       → n
    層次 2:   n/4 n/4 n/4 n/4   → n
    ...
    層次 log n: 1 1 1 ... 1 1   → n

    共 (log n + 1) 層，每層 O(n)
    總計：O(n log n)
    """
    comparisons = 0

    if len(arr) <= 1:
        return arr, comparisons

    mid = len(arr) // 2

    # 兩個子問題 - 2T(n/2)
    left, left_comp = merge_sort_recursive(arr[:mid])
    right, right_comp = merge_sort_recursive(arr[mid:])
    comparisons = left_comp + right_comp

    # 合併 - O(n)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result, comparisons


def count_inversions(arr: List[int]) -> Tuple[List[int], int]:
    """
    計算逆序對數量（Count Inversions）

    遞迴式：T(n) = 2T(n/2) + O(n) → O(n log n)

    逆序對定義：i < j 但 arr[i] > arr[j]
    這是 Merge Sort 的經典應用。
    """
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2

    left, left_inv = count_inversions(arr[:mid])
    right, right_inv = count_inversions(arr[mid:])

    # 合併時計算跨越中點的逆序對
    merged = []
    inversions = left_inv + right_inv
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            # left[i:] 中所有元素都與 right[j] 形成逆序對
            inversions += len(left) - i
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged, inversions


# ============================================================
# T(n) = 2T(n-1) + O(1) → O(2^n)
# 指數型遞迴
# ============================================================

def fibonacci_naive(n: int) -> int:
    """
    費波那契數列（Fibonacci - Naive）

    遞迴式：T(n) = T(n-1) + T(n-2) + O(1)

    粗略上界：T(n) ≤ 2T(n-1) + 1 → O(2^n)
    精確分析：T(n) = O(φ^n)，其中 φ = (1+√5)/2 ≈ 1.618

    遞迴樹分析：
    - 樹的形狀不是完整二元樹，但接近
    - 深度為 n
    - 節點數約為 φ^n

    警告：n > 35 時非常慢！
    """
    if n <= 1:
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


def hanoi_tower(n: int, source: str = 'A', target: str = 'C',
                auxiliary: str = 'B', moves: List = None) -> List[str]:
    """
    河內塔（Tower of Hanoi）

    遞迴式：T(n) = 2T(n-1) + O(1) → O(2^n)

    分析：
    T(n) = 2T(n-1) + 1
         = 2(2T(n-2) + 1) + 1 = 4T(n-2) + 2 + 1
         = 4(2T(n-3) + 1) + 3 = 8T(n-3) + 4 + 2 + 1
         = ...
         = 2^k × T(n-k) + (2^k - 1)

    令 k = n-1（T(1) = 1）：
    T(n) = 2^(n-1) × 1 + (2^(n-1) - 1) = 2^n - 1 = O(2^n)

    結論：移動 n 個盤子需要 2^n - 1 次移動
    """
    if moves is None:
        moves = []

    if n == 1:
        moves.append(f"移動盤子 1 從 {source} 到 {target}")
        return moves

    # 先把 n-1 個盤子移到輔助柱 - T(n-1)
    hanoi_tower(n - 1, source, auxiliary, target, moves)

    # 移動最大的盤子 - O(1)
    moves.append(f"移動盤子 {n} 從 {source} 到 {target}")

    # 把 n-1 個盤子從輔助柱移到目標柱 - T(n-1)
    hanoi_tower(n - 1, auxiliary, target, source, moves)

    return moves


# ============================================================
# 特殊遞迴式
# ============================================================

def log_star(n: int) -> int:
    """
    迭代對數（Iterated Logarithm, log* n）

    定義：log* n = 需要取幾次 log 才能使結果 ≤ 1

    這是一個成長極慢的函數：
    - log*(2) = 1
    - log*(4) = 2
    - log*(16) = 3
    - log*(65536) = 4
    - log*(2^65536) = 5

    在 Union-Find 的攤還分析中會用到。
    """
    if n <= 1:
        return 0

    count = 0
    while n > 1:
        n = n.bit_length() - 1  # 相當於 floor(log2(n))
        count += 1

    return count


# ============================================================
# 計數與驗證工具
# ============================================================

call_counts: Dict[str, int] = {}

def count_calls(func_name: str):
    """裝飾器：計算函數呼叫次數"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            call_counts[func_name] = call_counts.get(func_name, 0) + 1
            return func(*args, **kwargs)
        return wrapper
    return decorator


def reset_call_counts():
    """重置呼叫計數"""
    global call_counts
    call_counts = {}


def measure_time(func, *args):
    """測量執行時間"""
    start = time.time()
    result = func(*args)
    end = time.time()
    return end - start, result


# ============================================================
# 展示與比較
# ============================================================

def demo_recurrence_analysis():
    """展示各種遞迴式的時間複雜度"""
    import sys
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(15000)  # 暫時提高遞迴限制

    print("=" * 70)
    print("遞迴關係式分析展示（Recurrence Relations Analysis Demo）")
    print("=" * 70)

    # T(n) = T(n-1) + O(1) → O(n)
    print("\n【T(n) = T(n-1) + O(1) → O(n)】")
    print("-" * 50)
    for n in [100, 500, 900]:  # 使用較小的值避免遞迴限制
        t, result = measure_time(factorial_recursive, n)
        print(f"factorial({n:5d}): {t:.6f} 秒")

    # T(n) = T(n-1) + O(n) → O(n²)
    print("\n【T(n) = T(n-1) + O(n) → O(n²)】")
    print("-" * 50)
    import random
    for n in [100, 300, 500]:  # 減小以避免遞迴限制
        arr = list(range(n))
        random.shuffle(arr)
        t, _ = measure_time(selection_sort_recursive, arr.copy())
        print(f"selection_sort({n:4d} 元素): {t:.6f} 秒")

    # T(n) = T(n/2) + O(1) → O(log n)
    print("\n【T(n) = T(n/2) + O(1) → O(log n)】")
    print("-" * 50)
    for n in [1000, 100000, 10000000]:
        arr = list(range(n))
        target = n // 2
        t, _ = measure_time(binary_search_recursive, arr, target)
        print(f"binary_search({n:8d} 元素): {t:.8f} 秒")

    # T(n) = 2T(n/2) + O(n) → O(n log n)
    print("\n【T(n) = 2T(n/2) + O(n) → O(n log n)】")
    print("-" * 50)
    import random
    for n in [1000, 5000, 10000]:
        arr = list(range(n))
        random.shuffle(arr)
        t, (_, comparisons) = measure_time(merge_sort_recursive, arr)
        theoretical = n * (n.bit_length())  # n log n 的近似
        print(f"merge_sort({n:5d} 元素): {t:.6f} 秒, "
              f"比較次數: {comparisons}, 理論 n log n ≈ {theoretical}")

    # T(n) = 2T(n-1) + O(1) → O(2^n)
    print("\n【T(n) = 2T(n-1) + O(1) → O(2^n)】")
    print("-" * 50)
    print("河內塔移動次數（Tower of Hanoi Moves）:")
    for n in [3, 5, 10, 15, 20]:
        moves = hanoi_tower(n)
        theoretical = 2**n - 1
        print(f"hanoi({n:2d}): {len(moves):6d} 次移動, "
              f"理論 2^n - 1 = {theoretical}")


def demo_recursion_tree():
    """視覺化展示遞迴樹的概念"""
    print("\n" + "=" * 70)
    print("遞迴樹視覺化（Recursion Tree Visualization）")
    print("=" * 70)

    print("\n【T(n) = 2T(n/2) + n 的遞迴樹】")
    print("-" * 50)

    n = 16
    print(f"輸入大小 n = {n}\n")

    level = 0
    current_n = n
    total_work = 0

    print("層次  節點數    每節點工作   該層總工作")
    print("-" * 50)

    while current_n >= 1:
        nodes = 2 ** level
        work_per_node = current_n
        level_work = nodes * work_per_node
        total_work += level_work

        # 視覺化
        tree_viz = "  " * level + f"{'[' + str(current_n) + ']':^6}" * min(nodes, 4)
        if nodes > 4:
            tree_viz += " ..."

        print(f" {level:2d}     {nodes:4d}        {work_per_node:4d}         {level_work:4d}   {tree_viz}")

        level += 1
        current_n //= 2

    print("-" * 50)
    print(f"總工作量 = {total_work}")
    print(f"理論值 n log n = {n} × {n.bit_length()} = {n * n.bit_length()}")
    print(f"更精確：n × (log n + 1) = {n} × {n.bit_length()} = {n * n.bit_length()}")


def demo_inversion_count():
    """展示逆序對計算"""
    print("\n" + "=" * 70)
    print("逆序對計算（Inversion Count）- Merge Sort 應用")
    print("=" * 70)

    test_cases = [
        [1, 2, 3, 4, 5],      # 已排序，0 個逆序對
        [5, 4, 3, 2, 1],      # 逆序，最多逆序對
        [2, 4, 1, 3, 5],      # 部分逆序
        [1, 20, 6, 4, 5],     # 混合
    ]

    for arr in test_cases:
        _, inversions = count_inversions(arr.copy())
        max_inversions = len(arr) * (len(arr) - 1) // 2
        print(f"\n陣列: {arr}")
        print(f"逆序對數量: {inversions}")
        print(f"最大可能逆序對: {max_inversions}")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 基本遞迴式展示
    demo_recurrence_analysis()

    # 遞迴樹視覺化
    demo_recursion_tree()

    # 逆序對計算展示
    demo_inversion_count()

    # 迭代對數展示
    print("\n" + "=" * 70)
    print("迭代對數 log* n（Iterated Logarithm）")
    print("=" * 70)
    print("\nn\t\tlog*(n)")
    print("-" * 30)
    for n in [2, 4, 16, 256, 65536, 2**20, 2**30]:
        print(f"{n:15d}\t{log_star(n)}")
