# 動態規劃基本概念（Basic DP Concepts）

## 1. 概述（Overview）

**動態規劃（Dynamic Programming, DP）** 是解決最佳化問題的強大技術，由 Richard Bellman 在 1950 年代提出。

**核心思想**：
- 將大問題分解成重疊的子問題
- 儲存子問題的解（避免重複計算）
- 由子問題的解組合出原問題的解

**DP vs 分治法**：
| 特性 | 分治法 | 動態規劃 |
|------|--------|----------|
| 子問題 | 獨立不重疊 | 重疊 |
| 計算方式 | 遞迴 | 記憶化/表格 |
| 典型例子 | Merge Sort | Fibonacci |

## 2. DP 的兩個關鍵條件

### 2.1 最佳子結構（Optimal Substructure）

**定義**：問題的最佳解包含子問題的最佳解

**例子**：最短路徑
- 若 A → B → C 是 A 到 C 的最短路徑
- 則 A → B 必是 A 到 B 的最短路徑
- 且 B → C 必是 B 到 C 的最短路徑

### 2.2 重疊子問題（Overlapping Subproblems）

**定義**：子問題會被多次求解

**例子**：Fibonacci
```
fib(5)
├── fib(4)
│   ├── fib(3)
│   │   ├── fib(2)
│   │   └── fib(1)
│   └── fib(2)
└── fib(3)
    ├── fib(2)
    └── fib(1)

fib(3) 被計算了 2 次
fib(2) 被計算了 3 次
```

## 3. DP 的實作方式

### 3.1 Top-Down（記憶化搜尋，Memoization）

**思路**：遞迴 + 快取已計算的結果

```python
def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]
```

**優點**：
- 直觀，容易從遞迴式推導
- 只計算需要的子問題

**缺點**：
- 遞迴開銷
- 可能 stack overflow

### 3.2 Bottom-Up（表格法，Tabulation）

**思路**：從最小子問題開始，逐步建立答案

```python
def fib_table(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

**優點**：
- 無遞迴開銷
- 可優化空間複雜度

**缺點**：
- 需要決定計算順序
- 可能計算不需要的子問題

### 3.3 空間優化

很多時候只需要「最近幾個」子問題的解：

```python
def fib_optimized(n):
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    return prev1
```

**空間複雜度**：從 O(n) 降到 O(1)

## 4. DP 思維框架

### 4.1 解題步驟

1. **定義狀態**：dp[i] 代表什麼？
2. **找狀態轉移方程**：dp[i] 如何由更小的狀態推導？
3. **確定初始條件**：最小子問題的解是什麼？
4. **確定計算順序**：確保計算 dp[i] 時，所需的子問題已解決
5. **確定答案**：最終答案在哪個狀態？

### 4.2 常見狀態設計

| 問題類型 | 狀態設計 | 例子 |
|----------|----------|------|
| 序列 | dp[i] = 考慮前 i 個元素 | LIS |
| 雙序列 | dp[i][j] = A 前 i 個, B 前 j 個 | LCS |
| 區間 | dp[i][j] = 區間 [i, j] | 矩陣鏈乘積 |
| 背包 | dp[i][w] = 前 i 物品, 容量 w | 0/1 背包 |
| 網格 | dp[i][j] = 到 (i, j) 的... | 路徑計數 |

## 5. 經典入門問題

### 5.1 爬樓梯（Climbing Stairs）

**問題**：一次可以爬 1 或 2 階，到第 n 階有幾種方法？

**狀態**：dp[i] = 到第 i 階的方法數
**轉移**：dp[i] = dp[i-1] + dp[i-2]
**初始**：dp[0] = 1, dp[1] = 1

```python
def climb_stairs(n):
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

### 5.2 最小路徑和（Minimum Path Sum）

**問題**：從網格左上到右下，只能向右或向下，求最小路徑和

**狀態**：dp[i][j] = 到 (i, j) 的最小路徑和
**轉移**：dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
**初始**：dp[0][0] = grid[0][0]

```python
def min_path_sum(grid):
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]

    dp[0][0] = grid[0][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + grid[0][j]
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + grid[i][0]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

    return dp[m-1][n-1]
```

### 5.3 零錢兌換（Coin Change）

**問題**：給定硬幣面額，求湊出金額 amount 的最少硬幣數

**狀態**：dp[i] = 湊出金額 i 的最少硬幣數
**轉移**：dp[i] = min(dp[i - coin] + 1) for coin in coins
**初始**：dp[0] = 0

```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] != float('inf'):
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1
```

## 6. DP vs 貪婪法

| 特性 | 動態規劃 | 貪婪法 |
|------|----------|--------|
| 正確性 | 總是正確 | 需要證明 |
| 效率 | 通常較慢 | 通常較快 |
| 適用條件 | 最佳子結構+重疊 | 貪婪選擇性質 |
| 例子 | 0/1 背包 | 分數背包 |

**關鍵差異**：貪婪法做「局部最佳」選擇，DP 考慮「所有可能」

## 7. 複雜度分析

### 7.1 時間複雜度

```
時間複雜度 = 狀態數量 × 每個狀態的轉移成本
```

例如：
- Fibonacci：O(n) × O(1) = O(n)
- LCS：O(m×n) × O(1) = O(mn)
- 矩陣鏈乘積：O(n²) × O(n) = O(n³)

### 7.2 空間複雜度

- 未優化：= 狀態數量
- 優化後：通常可降低一個維度

## 8. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `dp_basics.py` | DP 基礎範例：Fibonacci、爬樓梯、最小路徑 |

## 9. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 509 | Fibonacci Number | Easy | 基礎 DP |
| 70 | Climbing Stairs | Easy | 基礎 DP |
| 64 | Minimum Path Sum | Medium | 網格 DP |
| 322 | Coin Change | Medium | 完全背包變體 |
| 62 | Unique Paths | Medium | 網格 DP |
| 63 | Unique Paths II | Medium | 有障礙的網格 DP |
| 198 | House Robber | Medium | 線性 DP |
| 213 | House Robber II | Medium | 環形 DP |
| 121 | Best Time to Buy Stock | Easy | 一維 DP |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 解釋 DP 的最佳子結構與重疊子問題 |
| 112 | 交大資工 | 用 DP 求解爬樓梯變體（步數可變） |
| 111 | 台大資工 | 比較 Top-Down 與 Bottom-Up 的優缺點 |
| 111 | 清大資工 | 設計 DP 演算法求最小路徑和 |
| 110 | 成大資工 | 分析 DP 演算法的時間/空間複雜度 |

## 10. 重要觀念

### 10.1 如何判斷用 DP？

1. 問題是「最佳化問題」或「計數問題」
2. 能找到重疊的子問題
3. 最佳解可由子問題的最佳解組成

### 10.2 DP 常見陷阱

1. **狀態定義不清**：導致轉移方程錯誤
2. **初始條件遺漏**：邊界情況沒處理好
3. **計算順序錯誤**：依賴的子問題還沒算
4. **忘記空間優化**：可能導致 MLE

### 10.3 DP 的「藝術」

> "動態規劃的難點不在於實作，而在於發現狀態和轉移方程"

好的狀態設計往往需要：
- 對問題的深入理解
- 嘗試不同的角度
- 大量的練習經驗

## 11. 延伸閱讀

- CLRS Chapter 15: Dynamic Programming
- 本 repo 後續 DP 單元（背包、LCS、矩陣鏈等）
