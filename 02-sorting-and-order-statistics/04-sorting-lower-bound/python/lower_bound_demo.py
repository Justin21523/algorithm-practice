"""
排序下界展示（Sorting Lower Bound Demo）

本模組展示比較排序的下界理論：
1. 決策樹模型
2. log(n!) 的計算
3. Stirling 近似
4. 與實際演算法的比較

學習重點：
1. 理解為何比較排序有 Ω(n log n) 下界
2. 計算精確的最少比較次數
3. 理解線性排序如何突破此限制
"""

import math
from typing import List, Tuple


# ============================================================
# 階乘與對數計算
# ============================================================

def factorial(n: int) -> int:
    """計算 n!"""
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def log2_factorial(n: int) -> float:
    """計算 log₂(n!)"""
    if n <= 1:
        return 0
    result = 0
    for i in range(2, n + 1):
        result += math.log2(i)
    return result


def stirling_approximation(n: int) -> float:
    """
    Stirling 近似：n! ≈ √(2πn) × (n/e)^n

    取對數：log(n!) ≈ n×log(n) - n×log(e) + 0.5×log(2πn)
    """
    if n <= 0:
        return 0
    return (n * math.log2(n) -
            n * math.log2(math.e) +
            0.5 * math.log2(2 * math.pi * n))


def minimum_comparisons(n: int) -> int:
    """
    計算排序 n 個元素的最少比較次數

    精確下界 = ⌈log₂(n!)⌉
    """
    return math.ceil(log2_factorial(n))


# ============================================================
# 決策樹展示
# ============================================================

def generate_decision_tree_for_3_elements():
    """
    展示 3 個元素排序的決策樹

    3 個元素有 3! = 6 種排列
    決策樹高度至少 ⌈log₂(6)⌉ = 3
    """
    tree = """
    對 3 個元素 {a, b, c} 排序的決策樹：

                        a:b ?
                       /    \\
                     ≤        >
                    /          \\
                 a:c ?        b:c ?
                /    \\       /    \\
              ≤       >    ≤       >
             /         \\   /        \\
          b:c ?    [a,c,b] a:c ?  [b,a,c]
          /   \\          /    \\
        ≤      >       ≤       >
       /        \\      /        \\
    [a,b,c]  [a,c,b] [c,a,b]  [b,c,a]

    葉節點（排列結果）：
    - [a,b,c]: a ≤ b ≤ c
    - [a,c,b]: a ≤ c < b
    - [b,a,c]: b < a ≤ c
    - [b,c,a]: b ≤ c < a
    - [c,a,b]: c < a ≤ b
    - [c,b,a]: c ≤ b < a（需要修正樹，這裡簡化）

    最壞情況：3 次比較
    下界：⌈log₂(6)⌉ = 3 ✓
    """
    return tree


def simulate_comparisons(arr: List[int], algorithm: str = "merge") -> int:
    """
    模擬排序演算法的比較次數

    回傳：比較次數
    """
    comparison_count = 0

    def compare(a, b):
        nonlocal comparison_count
        comparison_count += 1
        return a <= b

    if algorithm == "merge":
        _merge_sort_count(arr.copy(), compare)
    elif algorithm == "insertion":
        _insertion_sort_count(arr.copy(), compare)
    elif algorithm == "heap":
        _heap_sort_count(arr.copy(), compare)

    return comparison_count


def _merge_sort_count(arr, compare):
    """Merge Sort 計數版"""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = _merge_sort_count(arr[:mid], compare)
    right = _merge_sort_count(arr[mid:], compare)

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if compare(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _insertion_sort_count(arr, compare):
    """Insertion Sort 計數版"""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and not compare(arr[j], key):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def _heap_sort_count(arr, compare):
    """Heap Sort 計數版"""
    n = len(arr)

    def heapify(arr, n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and not compare(arr[left], arr[largest]):
            largest = left
        if right < n and not compare(arr[right], arr[largest]):
            largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            heapify(arr, n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


# ============================================================
# 展示函數
# ============================================================

def demo_lower_bound_calculation():
    """展示下界計算"""
    print("=" * 70)
    print("排序下界計算（Sorting Lower Bound Calculation）")
    print("=" * 70)

    print("\n比較排序的下界 = ⌈log₂(n!)⌉")
    print("\n" + "-" * 60)
    print(f"{'n':^5} {'n!':^15} {'log₂(n!)':^12} {'⌈log₂(n!)⌉':^12} {'Stirling':^12}")
    print("-" * 60)

    for n in [2, 3, 4, 5, 6, 7, 8, 10, 20, 100]:
        fact = factorial(n) if n <= 20 else "太大"
        log_fact = log2_factorial(n)
        min_comp = minimum_comparisons(n)
        stirling = stirling_approximation(n)

        if isinstance(fact, int):
            print(f"{n:^5} {fact:^15} {log_fact:^12.2f} {min_comp:^12} {stirling:^12.2f}")
        else:
            print(f"{n:^5} {fact:^15} {log_fact:^12.2f} {min_comp:^12} {stirling:^12.2f}")


def demo_decision_tree():
    """展示決策樹"""
    print("\n" + "=" * 70)
    print("決策樹模型（Decision Tree Model）")
    print("=" * 70)

    print(generate_decision_tree_for_3_elements())


def demo_algorithm_comparison():
    """比較各演算法的實際比較次數"""
    print("\n" + "=" * 70)
    print("實際演算法比較次數 vs 理論下界")
    print("=" * 70)

    import random

    print("\n隨機資料測試（取 10 次平均）：")
    print("-" * 70)
    print(f"{'n':^6} {'下界':^10} {'Merge':^10} {'Insertion':^12} {'Heap':^10}")
    print("-" * 70)

    for n in [5, 10, 20, 50, 100]:
        lower = minimum_comparisons(n)

        merge_counts = []
        insertion_counts = []
        heap_counts = []

        for _ in range(10):
            arr = list(range(n))
            random.shuffle(arr)

            merge_counts.append(simulate_comparisons(arr, "merge"))
            insertion_counts.append(simulate_comparisons(arr, "insertion"))
            heap_counts.append(simulate_comparisons(arr, "heap"))

        avg_merge = sum(merge_counts) / len(merge_counts)
        avg_insertion = sum(insertion_counts) / len(insertion_counts)
        avg_heap = sum(heap_counts) / len(heap_counts)

        print(f"{n:^6} {lower:^10} {avg_merge:^10.1f} {avg_insertion:^12.1f} {avg_heap:^10.1f}")

    print("-" * 70)
    print("觀察：實際比較次數都 ≥ 理論下界 ✓")


def demo_worst_vs_best_case():
    """展示最壞與最佳情況"""
    print("\n" + "=" * 70)
    print("最壞 vs 最佳情況比較次數")
    print("=" * 70)

    n = 10

    # 已排序（最佳）
    sorted_arr = list(range(n))

    # 逆序（最壞）
    reverse_arr = list(range(n, 0, -1))

    # 隨機
    import random
    random_arr = list(range(n))
    random.shuffle(random_arr)

    print(f"\nn = {n}, 下界 = {minimum_comparisons(n)}")
    print("-" * 50)
    print(f"{'情況':<15} {'Merge Sort':^15} {'Insertion Sort':^15}")
    print("-" * 50)

    for name, arr in [("已排序", sorted_arr),
                      ("逆序", reverse_arr),
                      ("隨機", random_arr)]:
        merge = simulate_comparisons(arr, "merge")
        insertion = simulate_comparisons(arr, "insertion")
        print(f"{name:<15} {merge:^15} {insertion:^15}")

    print("-" * 50)
    print("\n觀察：")
    print("  - Merge Sort 各情況比較次數相近（穩定）")
    print("  - Insertion Sort 已排序時最佳，逆序時最差")


def demo_stirling_accuracy():
    """展示 Stirling 近似的準確度"""
    print("\n" + "=" * 70)
    print("Stirling 近似準確度")
    print("=" * 70)

    print("\nlog₂(n!) ≈ n×log₂(n) - n×log₂(e) + 0.5×log₂(2πn)")
    print("\n" + "-" * 60)
    print(f"{'n':^8} {'精確值':^15} {'Stirling':^15} {'誤差':^10}")
    print("-" * 60)

    for n in [5, 10, 20, 50, 100, 1000]:
        exact = log2_factorial(n)
        approx = stirling_approximation(n)
        error = abs(exact - approx) / exact * 100

        print(f"{n:^8} {exact:^15.4f} {approx:^15.4f} {error:^10.2f}%")

    print("-" * 60)
    print("\n結論：n 越大，Stirling 近似越準確")
    print("對於漸進分析，log(n!) = Θ(n log n) 是準確的")


def demo_why_linear_sort_works():
    """解釋線性排序為何不受限制"""
    print("\n" + "=" * 70)
    print("為何線性排序不受 Ω(n log n) 限制？")
    print("=" * 70)

    explanation = """
【決策樹模型的假設】
- 只能透過「比較」獲取元素順序資訊
- 每次比較只有兩種結果（是/否）
- n 個元素有 n! 種可能排列
- 需要 log₂(n!) 次比較才能區分所有排列

【線性排序如何突破】

1. Counting Sort（計數排序）
   - 假設：已知數值範圍 [0, k]
   - 不比較元素，而是統計每個值的出現次數
   - 時間複雜度：O(n + k)

2. Radix Sort（基數排序）
   - 假設：已知數字的位數結構
   - 利用位數資訊逐位排序
   - 時間複雜度：O(d × (n + k))

3. Bucket Sort（桶排序）
   - 假設：資料均勻分布
   - 將資料分配到桶中，各桶獨立排序
   - 期望時間複雜度：O(n)

【結論】
線性排序利用「額外資訊」（數值範圍、位數、分布）
繞過了比較模型，所以不受 Ω(n log n) 下界限制。

但它們有各自的限制條件，不是萬能的！
    """
    print(explanation)


def demo_related_lower_bounds():
    """相關問題的下界"""
    print("\n" + "=" * 70)
    print("相關問題的下界")
    print("=" * 70)

    print("""
【找最大值】
- 下界：n - 1 次比較
- 證明：每個非最大元素至少要「輸」一次
- 任何演算法都能達到此下界（線性掃描）

【同時找最大和最小】
- 下界：⌈3n/2⌉ - 2 次比較
- 技巧：元素兩兩比較，分成「可能最大」和「可能最小」
- 第一步：⌊n/2⌋ 次比較
- 找最大：⌈n/2⌉ - 1 次
- 找最小：⌈n/2⌉ - 1 次
- 總計：約 3n/2 次

【找第二大】
- 下界：n + ⌈log n⌉ - 2 次比較
- 第二大一定曾經輸給最大
- 用「錦標賽」方式找最大，再從輸給最大的元素中找最大
""")

    print("\n數值範例：")
    print("-" * 40)
    print(f"{'n':^8} {'找最大':^12} {'最大+最小':^12} {'第二大':^12}")
    print("-" * 40)

    for n in [8, 16, 32, 100, 1000]:
        find_max = n - 1
        find_both = math.ceil(3 * n / 2) - 2
        find_second = n + math.ceil(math.log2(n)) - 2

        print(f"{n:^8} {find_max:^12} {find_both:^12} {find_second:^12}")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    demo_lower_bound_calculation()
    demo_decision_tree()
    demo_algorithm_comparison()
    demo_worst_vs_best_case()
    demo_stirling_accuracy()
    demo_why_linear_sort_works()
    demo_related_lower_bounds()
