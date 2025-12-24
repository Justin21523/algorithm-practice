"""
背包問題（Knapsack Problems）

本模組展示各類背包問題的實作：
1. 0/1 背包（每物品最多選 1 次）
2. 完全背包（每物品可選無限次）
3. 多重背包（每物品有數量限制）
4. 背包變體（子集和、分割等和、目標和）
5. 分數背包（貪婪法）

學習重點：
1. 理解不同背包類型的轉移方程差異
2. 掌握空間優化技巧（遍歷順序）
3. 學會將問題轉化為背包問題
"""

from typing import List, Tuple
import math


# ============================================================
# 0/1 背包（0/1 Knapsack）
# ============================================================

def knapsack_01_2d(weights: List[int], values: List[int], capacity: int) -> int:
    """
    0/1 背包 - 二維 DP 版本

    狀態：dp[i][w] = 考慮前 i 個物品，容量為 w 時的最大價值
    轉移：dp[i][w] = max(dp[i-1][w], dp[i-1][w-wt[i]] + val[i])

    時間複雜度：O(n × W)
    空間複雜度：O(n × W)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # 不選第 i 個物品
            dp[i][w] = dp[i - 1][w]
            # 選第 i 個物品
            if w >= weights[i - 1]:
                dp[i][w] = max(dp[i][w],
                               dp[i - 1][w - weights[i - 1]] + values[i - 1])

    return dp[n][capacity]


def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """
    0/1 背包 - 空間優化版本

    關鍵：從大到小遍歷容量，避免同一物品被選多次

    時間複雜度：O(n × W)
    空間複雜度：O(W)
    """
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # 從大到小遍歷！
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]


def knapsack_01_with_items(weights: List[int], values: List[int],
                           capacity: int) -> Tuple[int, List[int]]:
    """
    0/1 背包 - 回傳選了哪些物品
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if w >= weights[i - 1]:
                dp[i][w] = max(dp[i][w],
                               dp[i - 1][w - weights[i - 1]] + values[i - 1])

    # 回溯找出選了哪些物品
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)
            w -= weights[i - 1]

    return dp[n][capacity], selected[::-1]


# ============================================================
# 完全背包（Unbounded Knapsack）
# ============================================================

def knapsack_unbounded(weights: List[int], values: List[int], capacity: int) -> int:
    """
    完全背包 - 每個物品可選無限次

    關鍵：從小到大遍歷容量，允許同一物品被選多次

    時間複雜度：O(n × W)
    空間複雜度：O(W)
    """
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # 從小到大遍歷！
        for w in range(weights[i], capacity + 1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]


def coin_change_min(coins: List[int], amount: int) -> int:
    """
    零錢兌換 - 最少硬幣數（完全背包變體）

    轉移：dp[w] = min(dp[w], dp[w - coin] + 1)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for w in range(coin, amount + 1):
            if dp[w - coin] != float('inf'):
                dp[w] = min(dp[w], dp[w - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_count(coins: List[int], amount: int) -> int:
    """
    零錢兌換 II - 方法數（完全背包計數）

    轉移：dp[w] += dp[w - coin]

    注意：先遍歷硬幣，避免重複計數（組合而非排列）
    """
    dp = [0] * (amount + 1)
    dp[0] = 1

    for coin in coins:
        for w in range(coin, amount + 1):
            dp[w] += dp[w - coin]

    return dp[amount]


# ============================================================
# 多重背包（Bounded Knapsack）
# ============================================================

def knapsack_bounded_naive(weights: List[int], values: List[int],
                           counts: List[int], capacity: int) -> int:
    """
    多重背包 - 基本版本（拆成 0/1 背包）

    時間複雜度：O(W × Σcount[i])
    """
    # 將每個物品拆成多個獨立物品
    new_weights = []
    new_values = []

    for i in range(len(weights)):
        for _ in range(counts[i]):
            new_weights.append(weights[i])
            new_values.append(values[i])

    return knapsack_01(new_weights, new_values, capacity)


def knapsack_bounded_binary(weights: List[int], values: List[int],
                            counts: List[int], capacity: int) -> int:
    """
    多重背包 - 二進制優化

    將物品拆成 1, 2, 4, 8, ... 的組合
    例如：count=7 拆成 1, 2, 4

    時間複雜度：O(W × n × log(max_count))
    """
    new_weights = []
    new_values = []

    for i in range(len(weights)):
        c = counts[i]
        k = 1
        while k <= c:
            new_weights.append(weights[i] * k)
            new_values.append(values[i] * k)
            c -= k
            k *= 2
        if c > 0:
            new_weights.append(weights[i] * c)
            new_values.append(values[i] * c)

    return knapsack_01(new_weights, new_values, capacity)


# ============================================================
# 背包變體
# ============================================================

def subset_sum(nums: List[int], target: int) -> bool:
    """
    子集和問題：是否存在子集和為 target

    這是 0/1 背包的特例（價值 = 重量）
    """
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for t in range(target, num - 1, -1):
            dp[t] = dp[t] or dp[t - num]

    return dp[target]


def can_partition(nums: List[int]) -> bool:
    """
    分割等和子集：能否分成兩個和相等的子集

    轉化：找子集和為 sum/2
    """
    total = sum(nums)
    if total % 2 != 0:
        return False
    return subset_sum(nums, total // 2)


def find_target_sum_ways(nums: List[int], target: int) -> int:
    """
    目標和：用 + 和 - 組合出目標值的方法數

    設正數集合和為 P，負數集合和為 N
    P - N = target, P + N = sum
    所以 P = (target + sum) / 2

    轉化為找子集和為 P 的方法數
    """
    total = sum(nums)

    # 邊界檢查
    if (total + target) % 2 != 0 or total < abs(target):
        return 0

    new_target = (total + target) // 2

    dp = [0] * (new_target + 1)
    dp[0] = 1

    for num in nums:
        for t in range(new_target, num - 1, -1):
            dp[t] += dp[t - num]

    return dp[new_target]


def last_stone_weight_ii(stones: List[int]) -> int:
    """
    最後一塊石頭的重量 II

    兩堆石頭互相消除，求最小剩餘
    等價於：將石頭分成兩堆，使差最小
    等價於：找最接近 sum/2 的子集和
    """
    total = sum(stones)
    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True

    for stone in stones:
        for t in range(target, stone - 1, -1):
            dp[t] = dp[t] or dp[t - stone]

    # 找最大的可達子集和
    for t in range(target, -1, -1):
        if dp[t]:
            return total - 2 * t

    return total


# ============================================================
# 分數背包（Fractional Knapsack）- 貪婪法
# ============================================================

def fractional_knapsack(weights: List[int], values: List[int],
                        capacity: int) -> float:
    """
    分數背包 - 物品可以分割

    策略：按價值密度（value/weight）排序，貪婪選擇

    時間複雜度：O(n log n)
    """
    # 計算價值密度並排序
    items = [(v / w, w, v) for w, v in zip(weights, values)]
    items.sort(reverse=True)

    total_value = 0.0

    for density, w, v in items:
        if capacity >= w:
            total_value += v
            capacity -= w
        else:
            total_value += density * capacity
            break

    return total_value


# ============================================================
# 展示函數
# ============================================================

def demo_01_knapsack():
    """展示 0/1 背包"""
    print("=" * 70)
    print("0/1 背包問題")
    print("=" * 70)

    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 8

    print(f"\n物品：")
    for i, (w, v) in enumerate(zip(weights, values)):
        print(f"  物品 {i}: 重量 = {w}, 價值 = {v}")
    print(f"背包容量：{capacity}")

    # 二維 DP
    result = knapsack_01_2d(weights, values, capacity)
    print(f"\n二維 DP 結果：{result}")

    # 一維 DP
    result = knapsack_01(weights, values, capacity)
    print(f"一維 DP 結果：{result}")

    # 帶選擇方案
    result, selected = knapsack_01_with_items(weights, values, capacity)
    print(f"\n最大價值：{result}")
    print(f"選擇物品：{selected}")
    selected_weight = sum(weights[i] for i in selected)
    print(f"總重量：{selected_weight}")

    # 展示 DP 表格
    print("\nDP 表格（二維）：")
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if w >= weights[i - 1]:
                dp[i][w] = max(dp[i][w],
                               dp[i - 1][w - weights[i - 1]] + values[i - 1])

    print(f"      w: ", end="")
    for w in range(capacity + 1):
        print(f"{w:3}", end=" ")
    print()
    for i in range(n + 1):
        print(f"  i={i}: ", end="")
        for w in range(capacity + 1):
            print(f"{dp[i][w]:3}", end=" ")
        print()


def demo_unbounded_knapsack():
    """展示完全背包"""
    print("\n" + "=" * 70)
    print("完全背包問題")
    print("=" * 70)

    weights = [2, 3, 4]
    values = [3, 4, 5]
    capacity = 7

    print(f"\n物品（可無限選）：")
    for i, (w, v) in enumerate(zip(weights, values)):
        print(f"  物品 {i}: 重量 = {w}, 價值 = {v}")
    print(f"背包容量：{capacity}")

    result = knapsack_unbounded(weights, values, capacity)
    print(f"\n最大價值：{result}")

    # 零錢兌換
    print("\n零錢兌換範例：")
    coins = [1, 2, 5]
    amount = 11
    print(f"硬幣面額：{coins}，目標金額：{amount}")

    min_coins = coin_change_min(coins, amount)
    print(f"最少硬幣數：{min_coins}")

    num_ways = coin_change_count(coins, amount)
    print(f"方法數：{num_ways}")


def demo_bounded_knapsack():
    """展示多重背包"""
    print("\n" + "=" * 70)
    print("多重背包問題")
    print("=" * 70)

    weights = [2, 3, 4]
    values = [3, 4, 5]
    counts = [3, 2, 1]
    capacity = 10

    print(f"\n物品（有數量限制）：")
    for i, (w, v, c) in enumerate(zip(weights, values, counts)):
        print(f"  物品 {i}: 重量 = {w}, 價值 = {v}, 數量 = {c}")
    print(f"背包容量：{capacity}")

    result_naive = knapsack_bounded_naive(weights, values, counts, capacity)
    print(f"\n基本版本結果：{result_naive}")

    result_binary = knapsack_bounded_binary(weights, values, counts, capacity)
    print(f"二進制優化結果：{result_binary}")


def demo_variations():
    """展示背包變體"""
    print("\n" + "=" * 70)
    print("背包問題變體")
    print("=" * 70)

    # 子集和
    print("\n1. 子集和問題：")
    nums = [3, 34, 4, 12, 5, 2]
    target = 9
    print(f"   數列：{nums}")
    print(f"   目標：{target}")
    result = subset_sum(nums, target)
    print(f"   是否存在子集和為 {target}：{result}")

    # 分割等和子集
    print("\n2. 分割等和子集：")
    nums1 = [1, 5, 11, 5]
    nums2 = [1, 2, 3, 5]
    print(f"   {nums1} → {can_partition(nums1)}")
    print(f"   {nums2} → {can_partition(nums2)}")

    # 目標和
    print("\n3. 目標和：")
    nums = [1, 1, 1, 1, 1]
    target = 3
    print(f"   數列：{nums}，目標：{target}")
    result = find_target_sum_ways(nums, target)
    print(f"   方法數：{result}")

    # 最後一塊石頭
    print("\n4. 最後一塊石頭 II：")
    stones = [2, 7, 4, 1, 8, 1]
    print(f"   石頭：{stones}")
    result = last_stone_weight_ii(stones)
    print(f"   最小剩餘重量：{result}")


def demo_fractional_knapsack():
    """展示分數背包"""
    print("\n" + "=" * 70)
    print("分數背包（貪婪法）")
    print("=" * 70)

    weights = [10, 20, 30]
    values = [60, 100, 120]
    capacity = 50

    print(f"\n物品：")
    for i, (w, v) in enumerate(zip(weights, values)):
        density = v / w
        print(f"  物品 {i}: 重量 = {w}, 價值 = {v}, 密度 = {density:.2f}")
    print(f"背包容量：{capacity}")

    result = fractional_knapsack(weights, values, capacity)
    print(f"\n最大價值：{result:.2f}")

    print("\n選擇過程（按密度排序）：")
    items = [(v / w, w, v, i) for i, (w, v) in enumerate(zip(weights, values))]
    items.sort(reverse=True)
    remaining = capacity
    for density, w, v, idx in items:
        if remaining >= w:
            print(f"  物品 {idx}：全取，獲得價值 {v}")
            remaining -= w
        else:
            fraction = remaining / w
            print(f"  物品 {idx}：取 {fraction:.2f}，獲得價值 {fraction * v:.2f}")
            break


def demo_traversal_order():
    """展示遍歷順序的重要性"""
    print("\n" + "=" * 70)
    print("遍歷順序的重要性")
    print("=" * 70)

    print("""
【0/1 背包】從大到小遍歷
  for w in range(capacity, weight-1, -1):
      dp[w] = max(dp[w], dp[w-weight] + value)

  原因：確保每個物品只被選一次
  因為更新 dp[w] 時，dp[w-weight] 還是「不包含此物品」的值

【完全背包】從小到大遍歷
  for w in range(weight, capacity+1):
      dp[w] = max(dp[w], dp[w-weight] + value)

  原因：允許同一物品被選多次
  因為更新 dp[w] 時，dp[w-weight] 可能已經「包含此物品」
""")

    # 實例展示
    weights = [2]
    values = [3]
    capacity = 6

    print("範例：weight=2, value=3, capacity=6")

    # 0/1 背包
    dp_01 = [0] * (capacity + 1)
    print("\n0/1 背包（從大到小）：")
    for w in range(capacity, weights[0] - 1, -1):
        old_val = dp_01[w]
        dp_01[w] = max(dp_01[w], dp_01[w - weights[0]] + values[0])
        print(f"  dp[{w}]: {old_val} → {dp_01[w]}")
    print(f"  最終 dp = {dp_01}")
    print(f"  最大價值 = {dp_01[capacity]}（物品只選 1 次）")

    # 完全背包
    dp_unbounded = [0] * (capacity + 1)
    print("\n完全背包（從小到大）：")
    for w in range(weights[0], capacity + 1):
        old_val = dp_unbounded[w]
        dp_unbounded[w] = max(dp_unbounded[w],
                              dp_unbounded[w - weights[0]] + values[0])
        print(f"  dp[{w}]: {old_val} → {dp_unbounded[w]}")
    print(f"  最終 dp = {dp_unbounded}")
    print(f"  最大價值 = {dp_unbounded[capacity]}（物品選了 3 次）")


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # 0/1 背包
    demo_01_knapsack()

    # 完全背包
    demo_unbounded_knapsack()

    # 多重背包
    demo_bounded_knapsack()

    # 背包變體
    demo_variations()

    # 分數背包
    demo_fractional_knapsack()

    # 遍歷順序
    demo_traversal_order()
