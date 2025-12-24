"""
複雜度範例（Complexity Examples）

本模組展示各種時間複雜度的程式碼範例，
幫助理解如何分析演算法的漸進複雜度。

學習重點：
1. 識別程式碼中的基本操作（basic operation）
2. 計算操作執行次數與輸入大小 n 的關係
3. 使用漸進符號表示複雜度
"""

import time
import random
from typing import List, Optional


# ============================================================
# O(1) - 常數時間（Constant Time）
# ============================================================

def get_first_element(arr: List[int]) -> Optional[int]:
    """
    取得陣列第一個元素（Get First Element）

    時間複雜度：O(1)
    - 無論陣列多大，只需一次存取操作
    - 執行時間不隨輸入大小改變

    空間複雜度：O(1)
    """
    if len(arr) == 0:
        return None
    return arr[0]  # 一次操作，與 n 無關


def swap_elements(arr: List[int], i: int, j: int) -> None:
    """
    交換兩個元素（Swap Elements）

    時間複雜度：O(1)
    - 固定三次操作（讀取、讀取、寫入）
    """
    arr[i], arr[j] = arr[j], arr[i]


def is_even(n: int) -> bool:
    """
    判斷是否為偶數（Check Even）

    時間複雜度：O(1)
    - 一次位元運算或模運算
    """
    return n % 2 == 0  # 或 return (n & 1) == 0


# ============================================================
# O(log n) - 對數時間（Logarithmic Time）
# ============================================================

def binary_search(arr: List[int], target: int) -> int:
    """
    二分搜尋（Binary Search）

    時間複雜度：O(log n)
    - 每次迭代將搜尋範圍減半（divide by 2）
    - 最多執行 log₂(n) 次迭代
    - 範圍：n → n/2 → n/4 → ... → 1
    - 迭代次數 k：n/2ᵏ = 1 → k = log₂(n)

    空間複雜度：O(1)（迭代版本）

    參數:
        arr: 已排序的陣列（sorted array）
        target: 目標值

    回傳:
        目標值的索引，若不存在則回傳 -1
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        # 計算中間點（避免整數溢位的寫法）
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1   # 搜尋右半部
        else:
            right = mid - 1  # 搜尋左半部

    return -1


def count_digits(n: int) -> int:
    """
    計算數字的位數（Count Digits）

    時間複雜度：O(log n)
    - 每次除以 10，執行次數為數字的位數
    - 位數 = ⌊log₁₀(n)⌋ + 1

    範例：n = 12345 → 5 位數 → 5 次迭代
    """
    if n == 0:
        return 1

    count = 0
    n = abs(n)

    while n > 0:
        count += 1
        n //= 10  # 每次除以 10

    return count


def power_log(base: int, exp: int) -> int:
    """
    快速冪運算（Fast Exponentiation）

    時間複雜度：O(log n)
    - 使用二進位展開，每次將指數減半
    - 也稱為「二分冪」或「反覆平方法（repeated squaring）」

    原理：
    - x^10 = x^(1010₂) = x^8 × x^2
    - 只需計算 x^1, x^2, x^4, x^8... 共 O(log n) 項
    """
    result = 1

    while exp > 0:
        if exp % 2 == 1:       # 若指數為奇數
            result *= base
        base *= base           # base 平方
        exp //= 2              # 指數減半

    return result


# ============================================================
# O(n) - 線性時間（Linear Time）
# ============================================================

def linear_search(arr: List[int], target: int) -> int:
    """
    線性搜尋（Linear Search）

    時間複雜度：O(n)
    - 最壞情況需要遍歷整個陣列
    - 每個元素檢查一次

    比較：二分搜尋 O(log n) vs 線性搜尋 O(n)
    - n = 1,000,000 時
    - 二分搜尋：約 20 次比較
    - 線性搜尋：最多 1,000,000 次比較
    """
    for i in range(len(arr)):  # n 次迭代
        if arr[i] == target:   # O(1) 操作
            return i
    return -1


def find_max(arr: List[int]) -> Optional[int]:
    """
    尋找最大值（Find Maximum）

    時間複雜度：O(n)
    - 必須檢查每個元素才能確定最大值
    - 這是此問題的最優解（無法更快）
    """
    if len(arr) == 0:
        return None

    max_val = arr[0]
    for i in range(1, len(arr)):  # n-1 次比較
        if arr[i] > max_val:
            max_val = arr[i]

    return max_val


def sum_array(arr: List[int]) -> int:
    """
    計算陣列總和（Sum Array）

    時間複雜度：O(n)
    - 每個元素加一次
    """
    total = 0
    for num in arr:  # n 次迭代
        total += num  # O(1) 操作
    return total


# ============================================================
# O(n log n) - 線性對數時間（Linearithmic Time）
# ============================================================

def merge_sort(arr: List[int]) -> List[int]:
    """
    合併排序（Merge Sort）

    時間複雜度：O(n log n)
    - 分割：log n 層（每次減半）
    - 合併：每層處理 n 個元素
    - 總計：n × log n

    空間複雜度：O(n)（需要額外空間存放合併結果）

    這是比較排序（comparison sort）的最優複雜度！
    """
    # 基底情況（base case）
    if len(arr) <= 1:
        return arr

    # 分割（divide）
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])    # T(n/2)
    right = merge_sort(arr[mid:])   # T(n/2)

    # 合併（merge）- O(n)
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
    """
    合併兩個已排序陣列（Merge Two Sorted Arrays）

    時間複雜度：O(n)，其中 n = len(left) + len(right)
    """
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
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


# ============================================================
# O(n²) - 平方時間（Quadratic Time）
# ============================================================

def bubble_sort(arr: List[int]) -> List[int]:
    """
    泡沫排序（Bubble Sort）

    時間複雜度：O(n²)
    - 外層迴圈：n 次
    - 內層迴圈：平均 n/2 次
    - 總計：n × n/2 = O(n²)

    比較次數：n(n-1)/2 = (n² - n)/2

    空間複雜度：O(1)（原地排序）
    """
    arr = arr.copy()  # 不修改原陣列
    n = len(arr)

    for i in range(n):              # n 次
        for j in range(n - 1 - i):  # n-1, n-2, ..., 1 次
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def has_duplicate_naive(arr: List[int]) -> bool:
    """
    檢查重複元素（暴力法）（Check Duplicates - Naive）

    時間複雜度：O(n²)
    - 每對元素比較一次
    - 比較次數：C(n,2) = n(n-1)/2

    更好的解法：
    - 排序後檢查相鄰元素：O(n log n)
    - 使用 Hash Set：O(n)
    """
    n = len(arr)
    for i in range(n):          # n 次
        for j in range(i + 1, n):  # n-1, n-2, ..., 1 次
            if arr[i] == arr[j]:
                return True
    return False


def selection_sort(arr: List[int]) -> List[int]:
    """
    選擇排序（Selection Sort）

    時間複雜度：O(n²)
    - 不論輸入如何，都是 n²（沒有最佳情況優化）

    比較次數：n(n-1)/2（與泡沫排序相同）
    交換次數：n-1（優於泡沫排序）
    """
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):  # 找最小值
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    return arr


# ============================================================
# O(2ⁿ) - 指數時間（Exponential Time）
# ============================================================

def fibonacci_recursive(n: int) -> int:
    """
    費波那契數列（遞迴版，低效）（Fibonacci - Naive Recursive）

    時間複雜度：O(2ⁿ)
    - 每次呼叫產生兩個子呼叫
    - 形成二元樹，深度為 n
    - 節點數約為 2ⁿ

    空間複雜度：O(n)（遞迴深度）

    警告：n > 35 時就會非常慢！

    更好的解法：
    - 動態規劃：O(n) 時間，O(n) 或 O(1) 空間
    - 矩陣快速冪：O(log n) 時間
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def generate_subsets(arr: List[int]) -> List[List[int]]:
    """
    產生所有子集（Generate All Subsets）

    時間複雜度：O(2ⁿ)
    - n 個元素的集合有 2ⁿ 個子集
    - 每個子集需要 O(n) 時間複製
    - 總計：O(n × 2ⁿ)

    空間複雜度：O(n × 2ⁿ)（儲存所有子集）
    """
    result = [[]]

    for num in arr:
        # 對於每個新元素，將它加入所有現有子集
        new_subsets = [subset + [num] for subset in result]
        result.extend(new_subsets)

    return result


# ============================================================
# 複雜度比較實驗
# ============================================================

def measure_time(func, *args):
    """測量函數執行時間"""
    start = time.time()
    result = func(*args)
    end = time.time()
    return end - start, result


def complexity_comparison_demo():
    """比較不同複雜度的執行時間"""
    print("=" * 60)
    print("複雜度比較實驗（Complexity Comparison）")
    print("=" * 60)

    sizes = [100, 1000, 10000]

    for n in sizes:
        print(f"\n輸入大小 n = {n}")
        print("-" * 40)

        arr = list(range(n))
        random.shuffle(arr)

        # O(1)
        t, _ = measure_time(get_first_element, arr)
        print(f"O(1)     取得第一個元素：{t:.6f} 秒")

        # O(log n)
        sorted_arr = sorted(arr)
        t, _ = measure_time(binary_search, sorted_arr, n // 2)
        print(f"O(log n) 二分搜尋：    {t:.6f} 秒")

        # O(n)
        t, _ = measure_time(sum_array, arr)
        print(f"O(n)     陣列求和：    {t:.6f} 秒")

        # O(n log n)
        if n <= 10000:
            t, _ = measure_time(merge_sort, arr)
            print(f"O(n log n) 合併排序：  {t:.6f} 秒")

        # O(n²)
        if n <= 1000:
            t, _ = measure_time(bubble_sort, arr)
            print(f"O(n²)    泡沫排序：    {t:.6f} 秒")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 基本範例展示
    print("=" * 60)
    print("複雜度範例（Complexity Examples）")
    print("=" * 60)

    test_arr = [64, 34, 25, 12, 22, 11, 90]

    print("\n【O(1) 範例】")
    print(f"陣列：{test_arr}")
    print(f"第一個元素：{get_first_element(test_arr)}")

    print("\n【O(log n) 範例】")
    sorted_arr = sorted(test_arr)
    print(f"已排序陣列：{sorted_arr}")
    print(f"搜尋 25 的位置：{binary_search(sorted_arr, 25)}")
    print(f"2^10 = {power_log(2, 10)}")

    print("\n【O(n) 範例】")
    print(f"陣列總和：{sum_array(test_arr)}")
    print(f"最大值：{find_max(test_arr)}")

    print("\n【O(n log n) 範例】")
    print(f"合併排序結果：{merge_sort(test_arr)}")

    print("\n【O(n²) 範例】")
    print(f"泡沫排序結果：{bubble_sort(test_arr)}")
    print(f"有重複元素？{has_duplicate_naive([1, 2, 3, 2])}")

    print("\n【O(2ⁿ) 範例】")
    print(f"Fibonacci(10) = {fibonacci_recursive(10)}")
    print(f"[1,2,3] 的所有子集：{generate_subsets([1, 2, 3])}")

    # 執行時間比較
    print("\n")
    complexity_comparison_demo()
