# 背包問題（Knapsack Problems）

## 1. 概述（Overview）

背包問題是動態規劃最經典的問題類型，變體眾多，考試頻率極高。

**基本設定**：
- 有一個容量為 W 的背包
- 有 n 個物品，每個物品有重量 w[i] 和價值 v[i]
- 目標：在不超過容量的前提下，最大化總價值

## 2. 背包問題分類

| 類型 | 每個物品可選次數 | 典型應用 |
|------|------------------|----------|
| 0/1 背包 | 最多 1 次 | 物品選擇 |
| 完全背包 | 無限次 | 零錢兌換 |
| 多重背包 | 指定上限 | 庫存管理 |
| 分組背包 | 每組選 1 個 | 課程選擇 |
| 多維背包 | 多種限制 | 資源分配 |

## 3. 0/1 背包（0/1 Knapsack）

### 3.1 問題定義

每個物品只能選 0 次或 1 次（取或不取）

### 3.2 狀態定義

```
dp[i][w] = 考慮前 i 個物品，容量為 w 時的最大價值
```

### 3.3 狀態轉移

```
dp[i][w] = max(
    dp[i-1][w],           // 不選第 i 個物品
    dp[i-1][w-wt[i]] + val[i]  // 選第 i 個物品（若 w >= wt[i]）
)
```

### 3.4 實作

```python
def knapsack_01(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # 不選第 i 個物品
            dp[i][w] = dp[i-1][w]
            # 選第 i 個物品
            if w >= weights[i-1]:
                dp[i][w] = max(dp[i][w],
                               dp[i-1][w - weights[i-1]] + values[i-1])

    return dp[n][capacity]
```

### 3.5 空間優化

因為 dp[i] 只依賴 dp[i-1]，可以用一維陣列：

```python
def knapsack_01_optimized(weights, values, capacity):
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # 從大到小遍歷，避免同一物品被選多次
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]
```

**關鍵**：必須**從大到小**遍歷容量！

### 3.6 複雜度

- 時間：O(n × W)
- 空間：O(W)（優化後）

## 4. 完全背包（Unbounded Knapsack）

### 4.1 問題定義

每個物品可以選無限次

### 4.2 狀態轉移

```
dp[i][w] = max(
    dp[i-1][w],           // 不選第 i 種物品
    dp[i][w-wt[i]] + val[i]   // 選第 i 種物品（可繼續選）
)
```

**注意**：選物品時是 `dp[i]` 而非 `dp[i-1]`

### 4.3 空間優化版本

```python
def knapsack_unbounded(weights, values, capacity):
    dp = [0] * (capacity + 1)

    for i in range(len(weights)):
        # 從小到大遍歷，允許同一物品被選多次
        for w in range(weights[i], capacity + 1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])

    return dp[capacity]
```

**關鍵**：**從小到大**遍歷容量！

### 4.4 與 0/1 背包的差異

| 0/1 背包 | 完全背包 |
|----------|----------|
| 從大到小遍歷 | 從小到大遍歷 |
| 每物品最多選 1 次 | 每物品可選多次 |

## 5. 多重背包（Bounded Knapsack）

### 5.1 問題定義

每個物品有數量上限 c[i]

### 5.2 基本解法

將每個物品拆成 c[i] 個獨立物品，轉為 0/1 背包

**時間複雜度**：O(W × Σc[i])

### 5.3 二進制優化

將物品拆成 1, 2, 4, 8, ... 的組合：

```python
def knapsack_bounded_binary(weights, values, counts, capacity):
    # 二進制拆分
    new_weights, new_values = [], []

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

    return knapsack_01_optimized(new_weights, new_values, capacity)
```

**時間複雜度**：O(W × n × log(max_count))

## 6. 背包問題變體

### 6.1 恰好裝滿

**初始化改變**：
```python
dp[0] = 0
dp[1:] = -infinity  # 表示不可達
```

### 6.2 求方案數

**轉移方程改變**：
```python
dp[w] += dp[w - weights[i]]  # 加法而非取 max
```

### 6.3 求具體方案

需要額外記錄選擇路徑：
```python
# 回溯找出選了哪些物品
selected = []
w = capacity
for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        selected.append(i-1)
        w -= weights[i-1]
```

## 7. 經典應用

### 7.1 子集和問題（Subset Sum）

判斷是否存在子集和為 target

```python
def subset_sum(nums, target):
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for t in range(target, num - 1, -1):
            dp[t] = dp[t] or dp[t - num]

    return dp[target]
```

### 7.2 分割等和子集

判斷能否分成兩個和相等的子集

```python
def can_partition(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    return subset_sum(nums, total // 2)
```

### 7.3 目標和問題

用 + 和 - 組合出目標值

```python
def find_target_sum_ways(nums, target):
    # 設正數集合和為 P，負數集合和為 N
    # P - N = target, P + N = sum
    # 所以 P = (target + sum) / 2
    total = sum(nums)
    if (total + target) % 2 != 0 or total < abs(target):
        return 0

    new_target = (total + target) // 2
    dp = [0] * (new_target + 1)
    dp[0] = 1

    for num in nums:
        for t in range(new_target, num - 1, -1):
            dp[t] += dp[t - num]

    return dp[new_target]
```

## 8. 分數背包（Fractional Knapsack）

### 8.1 特點

物品可以分割，取部分

### 8.2 解法

**貪婪法**（不是 DP！）：按價值密度排序

```python
def fractional_knapsack(weights, values, capacity):
    items = [(v/w, w, v) for w, v in zip(weights, values)]
    items.sort(reverse=True)  # 按價值密度排序

    total_value = 0
    for density, w, v in items:
        if capacity >= w:
            total_value += v
            capacity -= w
        else:
            total_value += density * capacity
            break

    return total_value
```

**時間複雜度**：O(n log n)

## 9. 複雜度總結

| 背包類型 | 時間複雜度 | 空間複雜度 |
|----------|-----------|-----------|
| 0/1 背包 | O(nW) | O(W) |
| 完全背包 | O(nW) | O(W) |
| 多重背包（基本）| O(W×Σc[i]) | O(W) |
| 多重背包（優化）| O(nW log c) | O(W) |
| 分數背包 | O(n log n) | O(1) |

## 10. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `knapsack.py` | 各類背包問題實作與展示 |

## 11. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 416 | Partition Equal Subset Sum | Medium | 0/1 背包 |
| 494 | Target Sum | Medium | 0/1 背包變體 |
| 474 | Ones and Zeroes | Medium | 多維 0/1 背包 |
| 322 | Coin Change | Medium | 完全背包 |
| 518 | Coin Change 2 | Medium | 完全背包求方案數 |
| 377 | Combination Sum IV | Medium | 完全背包（排列）|
| 1049 | Last Stone Weight II | Medium | 0/1 背包 |
| 879 | Profitable Schemes | Hard | 多維背包 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 0/1 背包問題的 DP 解法與複雜度 |
| 112 | 交大資工 | 比較 0/1 背包與分數背包的差異 |
| 111 | 台大資工 | 背包問題的空間優化技巧 |
| 111 | 清大資工 | 完全背包問題的轉移方程推導 |
| 110 | 成大資工 | 多重背包的二進制優化 |

## 12. 重要觀念

### 12.1 為何 0/1 背包從大到小遍歷？

```
假設從小到大遍歷：
dp[3] = max(dp[3], dp[3-2] + val[0])  // dp[1] 已被更新
dp[4] = max(dp[4], dp[4-2] + val[0])  // dp[2] 已被更新
→ 同一物品被選了多次！

從大到小遍歷：
dp[4] = max(dp[4], dp[4-2] + val[0])  // dp[2] 還是舊值
dp[3] = max(dp[3], dp[3-2] + val[0])  // dp[1] 還是舊值
→ 正確！
```

### 12.2 背包問題的本質

背包問題本質上是「在限制條件下做選擇」：
- 限制：容量、數量、維度...
- 選擇：取或不取、取幾個...
- 目標：最大化、最小化、計數...

### 12.3 識別背包問題

看到這些關鍵字要想到背包：
- 「選或不選」→ 0/1 背包
- 「可以重複選」→ 完全背包
- 「恰好等於」→ 背包變體
- 「有幾種方法」→ 背包計數

## 13. 延伸閱讀

- CLRS Chapter 16.2: The 0-1 knapsack problem
- 本 repo `/05-greedy`（分數背包）
