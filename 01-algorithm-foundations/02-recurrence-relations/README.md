# 遞迴關係式（Recurrence Relations）

## 1. 概述（Overview）

遞迴關係式用於描述遞迴演算法的時間複雜度。當演算法將問題分解為子問題時，我們需要建立遞迴式來分析其效率。

## 2. 遞迴式的一般形式

```
T(n) = a·T(n/b) + f(n)
```

| 符號 | 意義 |
|------|------|
| T(n) | 輸入大小為 n 時的時間複雜度 |
| a | 子問題的數量（number of subproblems） |
| n/b | 每個子問題的大小（subproblem size） |
| f(n) | 分割與合併的成本（divide & combine cost） |

## 3. 求解方法

### 3.1 迭代法（Iteration Method）

**步驟**：
1. 展開遞迴式數次
2. 觀察規律
3. 求出通項
4. 代入基底情況

**範例**：T(n) = 2T(n/2) + n

```
T(n) = 2T(n/2) + n
     = 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n
     = 4[2T(n/8) + n/4] + 2n = 8T(n/8) + 3n
     = ...
     = 2^k · T(n/2^k) + k·n

令 n/2^k = 1，則 k = log n
T(n) = n·T(1) + n·log n = O(n log n)
```

### 3.2 遞迴樹法（Recursion Tree Method）

**步驟**：
1. 畫出遞迴呼叫的樹狀結構
2. 計算每層的工作量
3. 計算樹的高度
4. 加總所有層的工作量

**視覺化**：
```
T(n) = 2T(n/2) + n

層次        工作量
 0:          n           → n
 1:        n/2  n/2      → n
 2:      n/4 n/4 n/4 n/4 → n
 ...
log n:   1 1 1 ... 1 1 1 → n

總計：n × (log n + 1) = O(n log n)
```

### 3.3 代入法（Substitution Method）

**步驟**：
1. 猜測解的形式
2. 用數學歸納法證明

**範例**：證明 T(n) = 2T(n/2) + n = O(n log n)

猜測：T(n) ≤ c·n·log n

歸納步驟：
```
T(n) = 2T(n/2) + n
     ≤ 2·c·(n/2)·log(n/2) + n
     = c·n·log(n/2) + n
     = c·n·log n - c·n·log 2 + n
     = c·n·log n - c·n + n
     = c·n·log n - (c-1)·n
     ≤ c·n·log n  （當 c ≥ 1）
```

## 4. 常見遞迴式速查表

| 遞迴式 | 解 | 範例演算法 |
|--------|-----|-----------|
| T(n) = T(n-1) + O(1) | O(n) | 階乘計算 |
| T(n) = T(n-1) + O(n) | O(n²) | 選擇排序 |
| T(n) = T(n/2) + O(1) | O(log n) | 二分搜尋 |
| T(n) = T(n/2) + O(n) | O(n) | 快速選擇（平均） |
| T(n) = 2T(n/2) + O(1) | O(n) | 遍歷完整二元樹 |
| T(n) = 2T(n/2) + O(n) | O(n log n) | Merge Sort |
| T(n) = 2T(n/2) + O(n²) | O(n²) | 某些分治演算法 |
| T(n) = 3T(n/2) + O(n) | O(n^1.585) | Karatsuba 乘法 |
| T(n) = 7T(n/2) + O(n²) | O(n^2.807) | Strassen 矩陣乘法 |
| T(n) = 2T(n-1) + O(1) | O(2ⁿ) | 河內塔 |
| T(n) = T(n-1) + T(n-2) | O(φⁿ) ≈ O(1.618ⁿ) | Fibonacci（naive） |

## 5. 特殊技巧

### 5.1 換元法（Change of Variables）

對於 T(n) = T(√n) + 1：

令 m = log n，則 n = 2^m，√n = 2^(m/2)

```
T(2^m) = T(2^(m/2)) + 1
令 S(m) = T(2^m)
S(m) = S(m/2) + 1 = O(log m) = O(log log n)
```

### 5.2 處理向下/向上取整

通常可以忽略取整，因為不影響漸進複雜度：
- T(n) = T(⌊n/2⌋) + T(⌈n/2⌉) + n 仍然是 O(n log n)

## 6. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `recurrence_examples.py` | 各種遞迴演算法的時間分析 |
| `recursion_tree_visual.py` | 遞迴樹的視覺化 |

## 7. 相關練習題目

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 求解 T(n) = 4T(n/2) + n² |
| 112 | 交大資工 | 用迭代法求解 T(n) = T(n-1) + log n |
| 111 | 台大資工 | 畫出遞迴樹並求解 T(n) = 3T(n/4) + n |
| 111 | 清大資工 | 證明 T(n) = 2T(n/2) + n log n = O(n log² n) |
| 110 | 成大資工 | 分析 Quick Sort 最壞情況的遞迴式 |

## 8. 延伸閱讀

- CLRS Chapter 4: Divide-and-Conquer (4.3-4.5)
- 本 repo `/01-algorithm-foundations/03-master-theorem`（主定理）
