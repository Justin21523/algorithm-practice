"""
線性時間排序演算法（Linear-Time Sorting Algorithms）

本模組實作三種線性時間排序：
1. 計數排序（Counting Sort）
2. 基數排序（Radix Sort）
3. 桶排序（Bucket Sort）

學習重點：
1. 理解這些演算法如何打破 Ω(n log n) 下界
2. 了解各演算法的適用條件
3. 穩定性在 Radix Sort 中的關鍵作用
"""

import time
import random
from typing import List, Tuple
from collections import defaultdict


# ============================================================
# 計數排序（Counting Sort）
# ============================================================

def counting_sort(arr: List[int], max_val: int = None) -> List[int]:
    """
    計數排序（Counting Sort）

    核心思想：統計每個值出現的次數，依序輸出

    時間複雜度：O(n + k)，k 為數值範圍
    空間複雜度：O(n + k)
    穩定性：穩定（從後往前放置）

    限制：
    - 輸入必須是非負整數
    - 數值範圍 k 不能太大
    """
    if not arr:
        return []

    if max_val is None:
        max_val = max(arr)

    n = len(arr)

    # 計數陣列（Counting Array）
    count = [0] * (max_val + 1)

    # 統計每個值的出現次數
    for num in arr:
        count[num] += 1

    # 累加得到每個值的最終位置
    # count[i] 表示 <= i 的元素個數
    for i in range(1, max_val + 1):
        count[i] += count[i - 1]

    # 從後往前放置元素（保持穩定性）
    result = [0] * n
    for i in range(n - 1, -1, -1):
        result[count[arr[i]] - 1] = arr[i]
        count[arr[i]] -= 1

    return result


def counting_sort_simple(arr: List[int]) -> List[int]:
    """
    簡化版計數排序（不保證穩定性，但更直觀）
    """
    if not arr:
        return []

    min_val, max_val = min(arr), max(arr)
    range_size = max_val - min_val + 1

    # 計數
    count = [0] * range_size
    for num in arr:
        count[num - min_val] += 1

    # 重建陣列
    result = []
    for i, c in enumerate(count):
        result.extend([i + min_val] * c)

    return result


def counting_sort_with_trace(arr: List[int]) -> Tuple[List[int], List[str]]:
    """計數排序（含執行過程追蹤）"""
    if not arr:
        return [], []

    trace = []
    max_val = max(arr)
    n = len(arr)

    trace.append(f"輸入陣列：{arr}")
    trace.append(f"數值範圍：0 ~ {max_val}")

    # 計數
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    trace.append(f"計數結果：{count}")

    # 累加
    for i in range(1, max_val + 1):
        count[i] += count[i - 1]
    trace.append(f"累加結果：{count}")

    # 放置
    result = [0] * n
    for i in range(n - 1, -1, -1):
        result[count[arr[i]] - 1] = arr[i]
        count[arr[i]] -= 1
        trace.append(f"放置 {arr[i]} → 位置 {count[arr[i]]}: {result}")

    return result, trace


# ============================================================
# 基數排序（Radix Sort）
# ============================================================

def radix_sort(arr: List[int]) -> List[int]:
    """
    基數排序（Radix Sort - LSD）

    核心思想：從最低位到最高位，逐位使用穩定排序

    時間複雜度：O(d × (n + k))
    - d = 位數
    - k = 每位的可能值數（十進位 k=10）

    空間複雜度：O(n + k)
    穩定性：穩定（必須使用穩定排序）
    """
    if not arr:
        return []

    arr = arr.copy()
    max_val = max(arr)

    # 從最低位開始，逐位排序
    exp = 1  # 當前處理的位數（1=個位, 10=十位, ...）
    while max_val // exp > 0:
        arr = _counting_sort_by_digit(arr, exp)
        exp *= 10

    return arr


def _counting_sort_by_digit(arr: List[int], exp: int) -> List[int]:
    """
    對特定位數進行計數排序

    exp = 1 → 個位
    exp = 10 → 十位
    exp = 100 → 百位
    """
    n = len(arr)
    result = [0] * n
    count = [0] * 10  # 十進位，每位 0-9

    # 統計該位數字的出現次數
    for num in arr:
        digit = (num // exp) % 10
        count[digit] += 1

    # 累加
    for i in range(1, 10):
        count[i] += count[i - 1]

    # 從後往前放置（穩定性關鍵！）
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        result[count[digit] - 1] = arr[i]
        count[digit] -= 1

    return result


def radix_sort_with_trace(arr: List[int]) -> Tuple[List[int], List[str]]:
    """基數排序（含執行過程追蹤）"""
    if not arr:
        return [], []

    trace = []
    arr = arr.copy()
    max_val = max(arr)

    trace.append(f"輸入陣列：{arr}")
    trace.append(f"最大值：{max_val}，需要 {len(str(max_val))} 輪")

    exp = 1
    round_num = 1
    while max_val // exp > 0:
        digit_name = ["", "個", "十", "百", "千", "萬"][round_num] if round_num <= 5 else f"10^{round_num-1}"
        trace.append(f"\n第 {round_num} 輪（{digit_name}位）：")

        # 顯示每個數字的該位數
        digits = [(num // exp) % 10 for num in arr]
        trace.append(f"  該位數字：{digits}")

        arr = _counting_sort_by_digit(arr, exp)
        trace.append(f"  排序結果：{arr}")

        exp *= 10
        round_num += 1

    return arr, trace


# ============================================================
# 桶排序（Bucket Sort）
# ============================================================

def bucket_sort(arr: List[float]) -> List[float]:
    """
    桶排序（Bucket Sort）

    核心思想：將資料分配到桶中，各桶排序後合併

    假設：輸入資料均勻分布在 [0, 1) 區間

    時間複雜度：
    - 平均：O(n)（均勻分布時）
    - 最壞：O(n²)（所有元素落入同一桶）

    空間複雜度：O(n)
    """
    if not arr:
        return []

    n = len(arr)

    # 建立 n 個空桶
    buckets = [[] for _ in range(n)]

    # 將元素分配到桶中
    for num in arr:
        # 假設 num 在 [0, 1) 區間
        bucket_idx = min(int(num * n), n - 1)
        buckets[bucket_idx].append(num)

    # 對每個桶內部排序（使用插入排序）
    for bucket in buckets:
        _insertion_sort_inplace(bucket)

    # 合併所有桶
    result = []
    for bucket in buckets:
        result.extend(bucket)

    return result


def bucket_sort_general(arr: List[float], num_buckets: int = None) -> List[float]:
    """
    通用桶排序（支援任意範圍）
    """
    if not arr:
        return []

    n = len(arr)
    if num_buckets is None:
        num_buckets = n

    min_val, max_val = min(arr), max(arr)

    # 避免除以零
    if min_val == max_val:
        return arr.copy()

    range_size = max_val - min_val

    # 建立桶
    buckets = [[] for _ in range(num_buckets)]

    # 分配到桶
    for num in arr:
        # 計算桶索引
        bucket_idx = int((num - min_val) / range_size * (num_buckets - 1))
        bucket_idx = min(bucket_idx, num_buckets - 1)
        buckets[bucket_idx].append(num)

    # 排序並合併
    result = []
    for bucket in buckets:
        _insertion_sort_inplace(bucket)
        result.extend(bucket)

    return result


def _insertion_sort_inplace(arr: List):
    """原地插入排序"""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def bucket_sort_with_trace(arr: List[float]) -> Tuple[List[float], List[str]]:
    """桶排序（含執行過程追蹤）"""
    if not arr:
        return [], []

    trace = []
    n = len(arr)

    trace.append(f"輸入陣列：{[f'{x:.2f}' for x in arr]}")
    trace.append(f"桶數量：{n}")

    # 建立桶
    buckets = [[] for _ in range(n)]

    # 分配
    for num in arr:
        bucket_idx = min(int(num * n), n - 1)
        buckets[bucket_idx].append(num)
        trace.append(f"  {num:.2f} → 桶 {bucket_idx}")

    trace.append(f"\n分配後的桶：")
    for i, bucket in enumerate(buckets):
        if bucket:
            trace.append(f"  桶 {i}: {[f'{x:.2f}' for x in bucket]}")

    # 排序
    trace.append(f"\n各桶排序後：")
    for bucket in buckets:
        _insertion_sort_inplace(bucket)

    for i, bucket in enumerate(buckets):
        if bucket:
            trace.append(f"  桶 {i}: {[f'{x:.2f}' for x in bucket]}")

    # 合併
    result = []
    for bucket in buckets:
        result.extend(bucket)

    trace.append(f"\n合併結果：{[f'{x:.2f}' for x in result]}")

    return result, trace


# ============================================================
# 展示與比較
# ============================================================

def demo_counting_sort():
    """展示計數排序"""
    print("=" * 70)
    print("計數排序展示（Counting Sort Demo）")
    print("=" * 70)

    arr = [4, 2, 2, 8, 3, 3, 1]
    result, trace = counting_sort_with_trace(arr)

    for line in trace:
        print(line)


def demo_radix_sort():
    """展示基數排序"""
    print("\n" + "=" * 70)
    print("基數排序展示（Radix Sort Demo）")
    print("=" * 70)

    arr = [329, 457, 657, 839, 436, 720, 355]
    result, trace = radix_sort_with_trace(arr)

    for line in trace:
        print(line)


def demo_bucket_sort():
    """展示桶排序"""
    print("\n" + "=" * 70)
    print("桶排序展示（Bucket Sort Demo）")
    print("=" * 70)

    arr = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12, 0.23, 0.68]
    result, trace = bucket_sort_with_trace(arr)

    for line in trace:
        print(line)


def demo_stability_importance():
    """展示 Radix Sort 中穩定性的重要性"""
    print("\n" + "=" * 70)
    print("穩定性在 Radix Sort 中的重要性")
    print("=" * 70)

    arr = [21, 11, 32, 12, 31, 22]

    print(f"\n原始陣列：{arr}")
    print("\n如果使用穩定排序：")
    print("  個位排序後：[21, 11, 31, 32, 12, 22]（1結尾、2結尾各自穩定）")
    print("  十位排序後：[11, 12, 21, 22, 31, 32] ✓ 正確")

    print("\n如果使用不穩定排序：")
    print("  個位排序後：[31, 11, 21, 12, 32, 22]（1結尾的順序被打亂）")
    print("  十位排序後：可能得到 [11, 12, 21, 22, 31, 32] 或其他結果")
    print("  最終結果可能錯誤！")

    print(f"\n實際 Radix Sort 結果：{radix_sort(arr)}")


def demo_performance_comparison():
    """比較線性排序與比較排序的效能"""
    print("\n" + "=" * 70)
    print("線性排序 vs 比較排序 效能比較")
    print("=" * 70)

    # 整數排序比較
    print("\n【整數排序（值範圍 0-999）】")
    print("-" * 60)

    for n in [10000, 100000, 500000]:
        arr = [random.randint(0, 999) for _ in range(n)]

        # Counting Sort
        start = time.time()
        counting_sort(arr, 999)
        count_time = time.time() - start

        # Python 內建排序（Timsort，O(n log n)）
        start = time.time()
        sorted(arr)
        builtin_time = time.time() - start

        print(f"n = {n:6d}: Counting Sort = {count_time:.4f}s, "
              f"Python sorted = {builtin_time:.4f}s, "
              f"比值 = {builtin_time/count_time:.2f}x")

    # Radix Sort 測試
    print("\n【大整數排序（0 ~ 999999）】")
    print("-" * 60)

    for n in [10000, 100000, 500000]:
        arr = [random.randint(0, 999999) for _ in range(n)]

        # Radix Sort
        start = time.time()
        radix_sort(arr)
        radix_time = time.time() - start

        # Python 內建排序
        start = time.time()
        sorted(arr)
        builtin_time = time.time() - start

        print(f"n = {n:6d}: Radix Sort = {radix_time:.4f}s, "
              f"Python sorted = {builtin_time:.4f}s, "
              f"比值 = {builtin_time/radix_time:.2f}x")


def demo_when_to_use():
    """展示何時使用各種線性排序"""
    print("\n" + "=" * 70)
    print("何時使用線性排序？（When to Use Linear-Time Sort）")
    print("=" * 70)

    print("\n【Counting Sort 最佳使用場景】")
    print("-" * 50)
    print("✓ 學生成績排序（0-100）")
    print("✓ 年齡排序（0-150）")
    print("✓ ASCII 字元排序（0-127）")
    print("✗ 電話號碼（範圍太大）")
    print("✗ 浮點數（不是整數）")

    print("\n【Radix Sort 最佳使用場景】")
    print("-" * 50)
    print("✓ 電話號碼排序（固定位數）")
    print("✓ 身分證字號（固定長度字串）")
    print("✓ IP 位址")
    print("✗ 不等長字串（需要特殊處理）")

    print("\n【Bucket Sort 最佳使用場景】")
    print("-" * 50)
    print("✓ 均勻分布的浮點數")
    print("✓ 百分比資料")
    print("✗ 偏斜分布的資料")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 各演算法展示
    demo_counting_sort()
    demo_radix_sort()
    demo_bucket_sort()

    # 穩定性重要性
    demo_stability_importance()

    # 效能比較
    demo_performance_comparison()

    # 使用場景
    demo_when_to_use()

    # 正確性驗證
    print("\n" + "=" * 70)
    print("正確性驗證（Correctness Verification）")
    print("=" * 70)

    # 測試 Counting Sort
    test_arr = [random.randint(0, 100) for _ in range(100)]
    assert counting_sort(test_arr, 100) == sorted(test_arr)
    print("✓ Counting Sort 正確")

    # 測試 Radix Sort
    test_arr = [random.randint(0, 999999) for _ in range(100)]
    assert radix_sort(test_arr) == sorted(test_arr)
    print("✓ Radix Sort 正確")

    # 測試 Bucket Sort
    test_arr = [random.random() for _ in range(100)]
    result = bucket_sort(test_arr)
    assert result == sorted(test_arr), f"Bucket Sort failed"
    print("✓ Bucket Sort 正確")
