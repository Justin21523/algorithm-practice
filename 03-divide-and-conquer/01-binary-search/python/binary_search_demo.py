"""
二分搜尋完整展示（Binary Search Complete Demo）

本模組涵蓋：
1. 基本二分搜尋（迭代與遞迴）
2. 邊界搜尋變體（lower_bound, upper_bound）
3. 進階應用（旋轉陣列、峰值、答案二分）

學習重點：
1. 理解不同模板的適用場景
2. 避免常見的邊界錯誤
3. 掌握「在答案上二分」的技巧
"""

from typing import List, Optional, Callable
import math


# ============================================================
# 基本二分搜尋（Basic Binary Search）
# ============================================================

def binary_search_iterative(arr: List[int], target: int) -> int:
    """
    二分搜尋（迭代版本）

    時間複雜度：O(log n)
    空間複雜度：O(1)

    回傳：target 的索引，若不存在則回傳 -1
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        # 避免整數溢位的寫法
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # target 在右半部
        else:
            right = mid - 1  # target 在左半部

    return -1


def binary_search_recursive(arr: List[int], target: int,
                           left: int = None, right: int = None) -> int:
    """
    二分搜尋（遞迴版本）

    時間複雜度：O(log n)
    空間複雜度：O(log n) - 遞迴堆疊
    """
    if left is None:
        left = 0
    if right is None:
        right = len(arr) - 1

    # 基底情況
    if left > right:
        return -1

    mid = left + (right - left) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


# ============================================================
# 邊界搜尋變體（Boundary Search Variants）
# ============================================================

def lower_bound(arr: List[int], target: int) -> int:
    """
    找第一個 >= target 的位置（Lower Bound）

    等同於 C++ std::lower_bound

    若所有元素都 < target，回傳 len(arr)
    """
    left, right = 0, len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


def upper_bound(arr: List[int], target: int) -> int:
    """
    找第一個 > target 的位置（Upper Bound）

    等同於 C++ std::upper_bound

    若所有元素都 <= target，回傳 len(arr)
    """
    left, right = 0, len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left


def find_first_equal(arr: List[int], target: int) -> int:
    """找第一個等於 target 的位置，不存在則回傳 -1"""
    idx = lower_bound(arr, target)
    if idx < len(arr) and arr[idx] == target:
        return idx
    return -1


def find_last_equal(arr: List[int], target: int) -> int:
    """找最後一個等於 target 的位置，不存在則回傳 -1"""
    idx = upper_bound(arr, target) - 1
    if idx >= 0 and arr[idx] == target:
        return idx
    return -1


def count_occurrences(arr: List[int], target: int) -> int:
    """計算 target 出現的次數"""
    return upper_bound(arr, target) - lower_bound(arr, target)


def find_range(arr: List[int], target: int) -> List[int]:
    """
    找 target 的起始和結束位置

    LeetCode 34: Find First and Last Position of Element in Sorted Array
    """
    first = find_first_equal(arr, target)
    if first == -1:
        return [-1, -1]
    last = find_last_equal(arr, target)
    return [first, last]


# ============================================================
# 進階應用（Advanced Applications）
# ============================================================

def search_insert_position(arr: List[int], target: int) -> int:
    """
    搜尋插入位置

    LeetCode 35: Search Insert Position
    """
    return lower_bound(arr, target)


def search_rotated_array(arr: List[int], target: int) -> int:
    """
    在旋轉排序陣列中搜尋

    LeetCode 33: Search in Rotated Sorted Array

    範例：[4,5,6,7,0,1,2] 是 [0,1,2,4,5,6,7] 旋轉後的結果
    """
    if not arr:
        return -1

    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        # 判斷哪一半是有序的
        if arr[left] <= arr[mid]:  # 左半部有序
            if arr[left] <= target < arr[mid]:
                right = mid - 1  # target 在左半部
            else:
                left = mid + 1   # target 在右半部
        else:  # 右半部有序
            if arr[mid] < target <= arr[right]:
                left = mid + 1   # target 在右半部
            else:
                right = mid - 1  # target 在左半部

    return -1


def find_minimum_in_rotated(arr: List[int]) -> int:
    """
    在旋轉排序陣列中找最小值

    LeetCode 153: Find Minimum in Rotated Sorted Array
    """
    left, right = 0, len(arr) - 1

    while left < right:
        mid = (left + right) // 2

        if arr[mid] > arr[right]:
            # 最小值在右半部
            left = mid + 1
        else:
            # 最小值在左半部（含 mid）
            right = mid

    return arr[left]


def find_peak_element(arr: List[int]) -> int:
    """
    尋找峰值元素

    LeetCode 162: Find Peak Element

    峰值定義：比相鄰元素都大
    """
    left, right = 0, len(arr) - 1

    while left < right:
        mid = (left + right) // 2

        if arr[mid] < arr[mid + 1]:
            # 上坡，峰值在右邊
            left = mid + 1
        else:
            # 下坡或峰值，峰值在左邊（含 mid）
            right = mid

    return left


def sqrt_integer(x: int) -> int:
    """
    計算整數平方根

    LeetCode 69: Sqrt(x)

    找最大的 n 使得 n² <= x
    """
    if x < 2:
        return x

    left, right = 1, x // 2

    while left <= right:
        mid = (left + right) // 2
        square = mid * mid

        if square == x:
            return mid
        elif square < x:
            left = mid + 1
        else:
            right = mid - 1

    return right  # 回傳最後一個 mid² <= x 的 mid


# ============================================================
# 在答案上二分（Binary Search on Answer）
# ============================================================

def koko_eating_bananas(piles: List[int], h: int) -> int:
    """
    Koko 吃香蕉問題

    LeetCode 875: Koko Eating Bananas

    Koko 每小時最多吃 k 根香蕉，求最小的 k 使得能在 h 小時內吃完
    """
    def can_finish(k: int) -> bool:
        """以速度 k 能否在 h 小時內吃完"""
        hours = sum(math.ceil(pile / k) for pile in piles)
        return hours <= h

    # 答案範圍：[1, max(piles)]
    left, right = 1, max(piles)

    while left < right:
        mid = (left + right) // 2
        if can_finish(mid):
            right = mid  # 可以完成，嘗試更小的速度
        else:
            left = mid + 1  # 不能完成，需要更快

    return left


def ship_within_days(weights: List[int], days: int) -> int:
    """
    在 D 天內運送包裹的最低運載能力

    LeetCode 1011: Capacity To Ship Packages Within D Days
    """
    def can_ship(capacity: int) -> bool:
        """以容量 capacity 能否在 days 天內運完"""
        current_load = 0
        days_needed = 1

        for weight in weights:
            if current_load + weight > capacity:
                days_needed += 1
                current_load = weight
            else:
                current_load += weight

        return days_needed <= days

    # 答案範圍：[max(weights), sum(weights)]
    left, right = max(weights), sum(weights)

    while left < right:
        mid = (left + right) // 2
        if can_ship(mid):
            right = mid
        else:
            left = mid + 1

    return left


def split_array_largest_sum(nums: List[int], k: int) -> int:
    """
    分割陣列的最大值最小化

    LeetCode 410: Split Array Largest Sum

    將陣列分成 k 個非空連續子陣列，使得最大的子陣列和最小
    """
    def can_split(max_sum: int) -> bool:
        """能否將陣列分成 <= k 組，每組和 <= max_sum"""
        groups = 1
        current_sum = 0

        for num in nums:
            if current_sum + num > max_sum:
                groups += 1
                current_sum = num
            else:
                current_sum += num

        return groups <= k

    left, right = max(nums), sum(nums)

    while left < right:
        mid = (left + right) // 2
        if can_split(mid):
            right = mid
        else:
            left = mid + 1

    return left


# ============================================================
# 展示函數
# ============================================================

def demo_basic_binary_search():
    """展示基本二分搜尋"""
    print("=" * 70)
    print("基本二分搜尋（Basic Binary Search）")
    print("=" * 70)

    arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    print(f"\n陣列：{arr}")

    targets = [7, 10, 1, 19, 20]
    print("\n搜尋結果：")
    for target in targets:
        idx = binary_search_iterative(arr, target)
        result = f"索引 {idx}" if idx != -1 else "不存在"
        print(f"  搜尋 {target:2d}：{result}")


def demo_boundary_search():
    """展示邊界搜尋"""
    print("\n" + "=" * 70)
    print("邊界搜尋變體（Boundary Search Variants）")
    print("=" * 70)

    arr = [1, 2, 2, 2, 3, 4, 4, 5]
    print(f"\n陣列：{arr}")

    print("\nlower_bound（第一個 >= target）：")
    for target in [0, 2, 4, 6]:
        idx = lower_bound(arr, target)
        print(f"  lower_bound({target}) = {idx}")

    print("\nupper_bound（第一個 > target）：")
    for target in [0, 2, 4, 6]:
        idx = upper_bound(arr, target)
        print(f"  upper_bound({target}) = {idx}")

    print("\n尋找範圍：")
    for target in [2, 4, 6]:
        result = find_range(arr, target)
        count = count_occurrences(arr, target)
        print(f"  target={target}: 範圍={result}, 出現次數={count}")


def demo_rotated_array():
    """展示旋轉陣列搜尋"""
    print("\n" + "=" * 70)
    print("旋轉陣列搜尋（Rotated Array Search）")
    print("=" * 70)

    arr = [4, 5, 6, 7, 0, 1, 2]
    print(f"\n旋轉後的陣列：{arr}")
    print(f"原始排序：[0, 1, 2, 4, 5, 6, 7]")

    print("\n搜尋結果：")
    for target in [0, 4, 7, 3]:
        idx = search_rotated_array(arr, target)
        result = f"索引 {idx}" if idx != -1 else "不存在"
        print(f"  搜尋 {target}：{result}")

    print(f"\n最小值：{find_minimum_in_rotated(arr)}")


def demo_peak_finding():
    """展示峰值搜尋"""
    print("\n" + "=" * 70)
    print("峰值搜尋（Peak Finding）")
    print("=" * 70)

    test_cases = [
        [1, 2, 3, 1],
        [1, 2, 1, 3, 5, 6, 4],
        [1],
        [1, 2],
    ]

    for arr in test_cases:
        peak_idx = find_peak_element(arr)
        print(f"\n陣列：{arr}")
        print(f"峰值索引：{peak_idx}, 值：{arr[peak_idx]}")


def demo_binary_search_on_answer():
    """展示在答案上二分"""
    print("\n" + "=" * 70)
    print("在答案上二分（Binary Search on Answer）")
    print("=" * 70)

    # Koko 吃香蕉
    print("\n【Koko 吃香蕉問題】")
    piles = [3, 6, 7, 11]
    h = 8
    print(f"香蕉堆：{piles}，時間限制：{h} 小時")
    result = koko_eating_bananas(piles, h)
    print(f"最小吃香蕉速度：每小時 {result} 根")

    # 運送包裹
    print("\n【運送包裹問題】")
    weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    days = 5
    print(f"包裹重量：{weights}，天數限制：{days} 天")
    result = ship_within_days(weights, days)
    print(f"最小船容量：{result}")

    # 分割陣列
    print("\n【分割陣列最大值最小化】")
    nums = [7, 2, 5, 10, 8]
    k = 2
    print(f"陣列：{nums}，分成 {k} 組")
    result = split_array_largest_sum(nums, k)
    print(f"最大子陣列和的最小值：{result}")


def demo_sqrt():
    """展示整數平方根"""
    print("\n" + "=" * 70)
    print("整數平方根（Integer Square Root）")
    print("=" * 70)

    test_cases = [0, 1, 4, 8, 16, 100, 2147395599]

    print(f"\n{'x':>15} {'sqrt(x)':>10} {'驗證':>20}")
    print("-" * 50)

    for x in test_cases:
        result = sqrt_integer(x)
        verify = f"{result}² = {result*result}"
        print(f"{x:>15} {result:>10} {verify:>20}")


def demo_search_process():
    """展示二分搜尋的執行過程"""
    print("\n" + "=" * 70)
    print("二分搜尋執行過程（Search Process Visualization）")
    print("=" * 70)

    arr = [1, 3, 5, 7, 9, 11, 13, 15]
    target = 11

    print(f"\n陣列：{arr}")
    print(f"目標：{target}")
    print("\n執行過程：")
    print("-" * 50)

    left, right = 0, len(arr) - 1
    step = 1

    while left <= right:
        mid = (left + right) // 2
        print(f"第 {step} 步：left={left}, right={right}, mid={mid}, arr[mid]={arr[mid]}")

        if arr[mid] == target:
            print(f"找到！索引 = {mid}")
            break
        elif arr[mid] < target:
            print(f"  {arr[mid]} < {target}，搜尋右半部")
            left = mid + 1
        else:
            print(f"  {arr[mid]} > {target}，搜尋左半部")
            right = mid - 1

        step += 1


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    demo_basic_binary_search()
    demo_boundary_search()
    demo_rotated_array()
    demo_peak_finding()
    demo_binary_search_on_answer()
    demo_sqrt()
    demo_search_process()

    # 正確性驗證
    print("\n" + "=" * 70)
    print("正確性驗證")
    print("=" * 70)

    # 測試基本搜尋
    arr = list(range(0, 100, 2))  # 偶數
    for x in arr:
        assert binary_search_iterative(arr, x) == arr.index(x)
    for x in range(1, 100, 2):  # 奇數（不存在）
        assert binary_search_iterative(arr, x) == -1
    print("✓ 基本二分搜尋正確")

    # 測試邊界搜尋
    arr = [1, 2, 2, 2, 3, 4, 4, 5]
    assert lower_bound(arr, 2) == 1
    assert upper_bound(arr, 2) == 4
    assert count_occurrences(arr, 2) == 3
    print("✓ 邊界搜尋正確")

    # 測試平方根
    for x in range(100):
        result = sqrt_integer(x)
        assert result * result <= x < (result + 1) * (result + 1)
    print("✓ 整數平方根正確")

    print("\n所有測試通過！")
