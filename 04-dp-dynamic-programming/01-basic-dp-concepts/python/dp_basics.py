"""
動態規劃基本概念（Basic DP Concepts）

本模組展示 DP 的基礎概念與經典入門問題：
1. Fibonacci 數列（三種方法比較）
2. 爬樓梯問題
3. 最小路徑和
4. 零錢兌換
5. 打家劫舍（House Robber）

學習重點：
1. 理解 Top-Down vs Bottom-Up
2. 掌握狀態定義與轉移方程
3. 學會空間優化技巧
"""

import time
from typing import List, Dict, Optional
from functools import lru_cache


# ============================================================
# Fibonacci 數列 - DP 經典入門
# ============================================================

def fib_recursive(n: int) -> int:
    """
    Fibonacci - 單純遞迴版本

    時間複雜度：O(2^n)（指數級！）
    空間複雜度：O(n)（遞迴深度）

    問題：大量重複計算
    """
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n: int, memo: Dict[int, int] = None) -> int:
    """
    Fibonacci - Top-Down（記憶化搜尋）

    時間複雜度：O(n)
    空間複雜度：O(n)

    優點：只計算需要的子問題
    """
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_table(n: int) -> int:
    """
    Fibonacci - Bottom-Up（表格法）

    時間複雜度：O(n)
    空間複雜度：O(n)

    優點：無遞迴開銷
    """
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def fib_optimized(n: int) -> int:
    """
    Fibonacci - 空間優化版本

    時間複雜度：O(n)
    空間複雜度：O(1)

    關鍵觀察：只需要前兩個值
    """
    if n <= 1:
        return n

    prev2, prev1 = 0, 1

    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr

    return prev1


# ============================================================
# 爬樓梯問題（Climbing Stairs）
# ============================================================

def climb_stairs(n: int) -> int:
    """
    爬樓梯：一次爬 1 或 2 階，到第 n 階有幾種方法？

    狀態定義：dp[i] = 到達第 i 階的方法數
    轉移方程：dp[i] = dp[i-1] + dp[i-2]
            （從 i-1 爬 1 階，或從 i-2 爬 2 階）
    初始條件：dp[0] = 1（原地）, dp[1] = 1

    時間複雜度：O(n)
    空間複雜度：O(1)（優化後）
    """
    if n <= 1:
        return 1

    prev2, prev1 = 1, 1

    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr

    return prev1


def climb_stairs_k_steps(n: int, k: int) -> int:
    """
    爬樓梯變體：一次可爬 1 到 k 階

    狀態定義：dp[i] = 到達第 i 階的方法數
    轉移方程：dp[i] = Σ dp[i-j] for j = 1 to min(i, k)

    時間複雜度：O(n × k)
    空間複雜度：O(n)
    """
    if n <= 0:
        return 1 if n == 0 else 0

    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            dp[i] += dp[i - j]

    return dp[n]


# ============================================================
# 最小路徑和（Minimum Path Sum）
# ============================================================

def min_path_sum(grid: List[List[int]]) -> int:
    """
    最小路徑和：從左上到右下，只能向右或向下

    狀態定義：dp[i][j] = 到達 (i, j) 的最小路徑和
    轉移方程：dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
    初始條件：第一行和第一列只有一種走法

    時間複雜度：O(m × n)
    空間複雜度：O(m × n)，可優化到 O(n)
    """
    if not grid or not grid[0]:
        return 0

    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]

    # 初始化起點
    dp[0][0] = grid[0][0]

    # 初始化第一行
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    # 初始化第一列
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + grid[i][0]

    # 填表
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    return dp[m - 1][n - 1]


def min_path_sum_optimized(grid: List[List[int]]) -> int:
    """
    最小路徑和 - 空間優化版本

    空間複雜度：O(n)
    """
    if not grid or not grid[0]:
        return 0

    m, n = len(grid), len(grid[0])
    dp = [0] * n

    # 初始化第一行
    dp[0] = grid[0][0]
    for j in range(1, n):
        dp[j] = dp[j - 1] + grid[0][j]

    # 逐行更新
    for i in range(1, m):
        dp[0] += grid[i][0]  # 第一列只能從上面來
        for j in range(1, n):
            dp[j] = grid[i][j] + min(dp[j], dp[j - 1])

    return dp[n - 1]


# ============================================================
# 路徑計數（Unique Paths）
# ============================================================

def unique_paths(m: int, n: int) -> int:
    """
    路徑計數：從左上到右下，只能向右或向下，有幾條路徑？

    狀態定義：dp[i][j] = 到達 (i, j) 的路徑數
    轉移方程：dp[i][j] = dp[i-1][j] + dp[i][j-1]
    初始條件：第一行和第一列都是 1

    時間複雜度：O(m × n)
    空間複雜度：O(n)（優化後）
    """
    dp = [1] * n

    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]

    return dp[n - 1]


def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    """
    有障礙物的路徑計數

    grid[i][j] = 1 表示障礙物
    """
    if not grid or not grid[0] or grid[0][0] == 1:
        return 0

    m, n = len(grid), len(grid[0])
    dp = [0] * n
    dp[0] = 1

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                dp[j] = 0
            elif j > 0:
                dp[j] += dp[j - 1]

    return dp[n - 1]


# ============================================================
# 零錢兌換（Coin Change）
# ============================================================

def coin_change(coins: List[int], amount: int) -> int:
    """
    零錢兌換：求湊出 amount 的最少硬幣數

    狀態定義：dp[i] = 湊出金額 i 的最少硬幣數
    轉移方程：dp[i] = min(dp[i - coin] + 1) for coin in coins
    初始條件：dp[0] = 0

    時間複雜度：O(amount × len(coins))
    空間複雜度：O(amount)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] != float('inf'):
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_ways(coins: List[int], amount: int) -> int:
    """
    零錢兌換 II：求湊出 amount 的方法數（組合，不是排列）

    狀態定義：dp[i] = 湊出金額 i 的方法數
    轉移方程：dp[i] += dp[i - coin] for coin in coins

    關鍵：先遍歷硬幣，再遍歷金額（避免重複計數）

    時間複雜度：O(amount × len(coins))
    空間複雜度：O(amount)
    """
    dp = [0] * (amount + 1)
    dp[0] = 1

    for coin in coins:  # 先遍歷硬幣！
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]

    return dp[amount]


# ============================================================
# 打家劫舍（House Robber）
# ============================================================

def house_robber(nums: List[int]) -> int:
    """
    打家劫舍：不能偷相鄰房子，求最大金額

    狀態定義：dp[i] = 考慮前 i 個房子能偷的最大金額
    轉移方程：dp[i] = max(dp[i-1], dp[i-2] + nums[i])
            （不偷第 i 個 vs 偷第 i 個）
    初始條件：dp[0] = nums[0], dp[1] = max(nums[0], nums[1])

    時間複雜度：O(n)
    空間複雜度：O(1)
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    prev2 = nums[0]
    prev1 = max(nums[0], nums[1])

    for i in range(2, len(nums)):
        curr = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, curr

    return prev1


def house_robber_circular(nums: List[int]) -> int:
    """
    打家劫舍 II：房子圍成一圈

    策略：分成兩種情況
    1. 不偷第一個：考慮 nums[1:n]
    2. 不偷最後一個：考慮 nums[0:n-1]
    取兩者的最大值
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]

    def rob_range(start: int, end: int) -> int:
        if start >= end:
            return 0
        if start + 1 == end:
            return nums[start]

        prev2 = nums[start]
        prev1 = max(nums[start], nums[start + 1])

        for i in range(start + 2, end):
            curr = max(prev1, prev2 + nums[i])
            prev2, prev1 = prev1, curr

        return prev1

    n = len(nums)
    return max(rob_range(0, n - 1), rob_range(1, n))


# ============================================================
# 展示函數
# ============================================================

def demo_fibonacci_comparison():
    """比較 Fibonacci 的不同實作"""
    print("=" * 70)
    print("Fibonacci 實作比較")
    print("=" * 70)

    print("\n方法說明：")
    print("  1. 純遞迴：O(2^n) - 大量重複計算")
    print("  2. 記憶化：O(n) - Top-Down with cache")
    print("  3. 表格法：O(n) - Bottom-Up")
    print("  4. 優化版：O(n) 時間, O(1) 空間")

    print("\n計算 F(30) 的時間比較：")
    print("-" * 50)

    # 純遞迴（較小的 n）
    n = 30
    start = time.perf_counter()
    result = fib_recursive(n)
    time_recursive = time.perf_counter() - start
    print(f"純遞迴：F({n}) = {result}, 耗時 {time_recursive*1000:.2f} ms")

    # 記憶化
    start = time.perf_counter()
    result = fib_memo(n)
    time_memo = time.perf_counter() - start
    print(f"記憶化：F({n}) = {result}, 耗時 {time_memo*1000:.4f} ms")

    # 表格法
    start = time.perf_counter()
    result = fib_table(n)
    time_table = time.perf_counter() - start
    print(f"表格法：F({n}) = {result}, 耗時 {time_table*1000:.4f} ms")

    # 優化版
    start = time.perf_counter()
    result = fib_optimized(n)
    time_opt = time.perf_counter() - start
    print(f"優化版：F({n}) = {result}, 耗時 {time_opt*1000:.4f} ms")

    print(f"\n加速比（純遞迴 vs 優化版）：{time_recursive/time_opt:.0f}x")


def demo_climbing_stairs():
    """展示爬樓梯問題"""
    print("\n" + "=" * 70)
    print("爬樓梯問題")
    print("=" * 70)

    print("\n基本版（一次爬 1 或 2 階）：")
    for n in [1, 2, 3, 4, 5, 10]:
        ways = climb_stairs(n)
        print(f"  n = {n}: {ways} 種方法")

    print("\n變體（一次可爬 1 到 k 階）：")
    n = 5
    for k in [2, 3, 4]:
        ways = climb_stairs_k_steps(n, k)
        print(f"  n = {n}, k = {k}: {ways} 種方法")


def demo_min_path_sum():
    """展示最小路徑和"""
    print("\n" + "=" * 70)
    print("最小路徑和")
    print("=" * 70)

    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]

    print("\n網格：")
    for row in grid:
        print(f"  {row}")

    result = min_path_sum(grid)
    print(f"\n最小路徑和：{result}")
    print("路徑：1 → 3 → 1 → 1 → 1 = 7")

    # 展示 DP 表格
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = grid[0][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + grid[0][j]
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    print("\nDP 表格（累積最小路徑和）：")
    for row in dp:
        print(f"  {row}")


def demo_unique_paths():
    """展示路徑計數"""
    print("\n" + "=" * 70)
    print("路徑計數")
    print("=" * 70)

    print("\n基本版（m × n 網格）：")
    for m, n in [(3, 3), (3, 7), (7, 3)]:
        paths = unique_paths(m, n)
        print(f"  {m} × {n} 網格：{paths} 條路徑")

    print("\n有障礙物版：")
    grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    print("  網格（1 表示障礙物）：")
    for row in grid:
        print(f"    {row}")
    paths = unique_paths_with_obstacles(grid)
    print(f"  路徑數：{paths}")


def demo_coin_change():
    """展示零錢兌換"""
    print("\n" + "=" * 70)
    print("零錢兌換")
    print("=" * 70)

    coins = [1, 2, 5]
    amounts = [11, 3, 0, 7]

    print(f"\n硬幣面額：{coins}")

    print("\n最少硬幣數：")
    for amount in amounts:
        result = coin_change(coins, amount)
        print(f"  amount = {amount}: {result} 個硬幣")

    print("\n方法數（組合）：")
    for amount in [5, 7, 11]:
        ways = coin_change_ways(coins, amount)
        print(f"  amount = {amount}: {ways} 種方法")


def demo_house_robber():
    """展示打家劫舍"""
    print("\n" + "=" * 70)
    print("打家劫舍")
    print("=" * 70)

    test_cases = [
        [1, 2, 3, 1],
        [2, 7, 9, 3, 1],
        [2, 1, 1, 2],
    ]

    print("\n基本版（線性排列）：")
    for nums in test_cases:
        result = house_robber(nums)
        print(f"  {nums} → 最大金額：{result}")

    print("\n環形版（首尾相鄰）：")
    for nums in test_cases:
        result = house_robber_circular(nums)
        print(f"  {nums} → 最大金額：{result}")


def demo_dp_framework():
    """展示 DP 思維框架"""
    print("\n" + "=" * 70)
    print("DP 思維框架")
    print("=" * 70)

    framework = """
解題步驟：

1. 定義狀態
   - dp[i] / dp[i][j] 代表什麼？
   - 狀態要能表達「子問題的解」

2. 找狀態轉移方程
   - dp[i] 如何由更小的狀態推導？
   - 這是最關鍵的一步！

3. 確定初始條件
   - 最小子問題的解是什麼？
   - 邊界情況要處理好

4. 確定計算順序
   - Bottom-Up：從小到大
   - Top-Down：遞迴 + 記憶化

5. 確定答案
   - 最終答案在哪個狀態？
   - 可能是 dp[n]、dp[m][n]、max(dp[i])...

常見模式：

┌─────────────┬──────────────────────────────┐
│ 問題類型    │ 狀態設計                     │
├─────────────┼──────────────────────────────┤
│ 線性序列    │ dp[i] = 前 i 個元素的...     │
│ 雙序列      │ dp[i][j] = A的前i個, B的前j個│
│ 區間        │ dp[i][j] = 區間 [i,j] 的...  │
│ 背包        │ dp[i][w] = 前i物品,容量w的...│
│ 網格        │ dp[i][j] = 位置 (i,j) 的...  │
│ 狀態壓縮    │ dp[mask] = 集合 mask 的...   │
└─────────────┴──────────────────────────────┘
"""
    print(framework)


# ============================================================
# 主程式
# ============================================================

if __name__ == "__main__":
    # Fibonacci 比較
    demo_fibonacci_comparison()

    # 爬樓梯
    demo_climbing_stairs()

    # 最小路徑和
    demo_min_path_sum()

    # 路徑計數
    demo_unique_paths()

    # 零錢兌換
    demo_coin_change()

    # 打家劫舍
    demo_house_robber()

    # DP 框架
    demo_dp_framework()
