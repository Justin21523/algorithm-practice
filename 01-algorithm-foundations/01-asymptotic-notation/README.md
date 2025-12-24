# 漸進符號（Asymptotic Notation）

## 1. 概述（Overview）

漸進符號用於描述演算法的效率，讓我們能夠比較不同演算法的成長率（growth rate），而不受硬體或實作細節影響。

## 2. 三種主要符號

### 2.1 Big-O：漸進上界（Asymptotic Upper Bound）

**定義**：f(n) = O(g(n)) 若且唯若存在正常數 c 和 n₀，使得對所有 n ≥ n₀：
```
0 ≤ f(n) ≤ c·g(n)
```

**意義**：f(n) 的成長速度「最多」和 g(n) 一樣快。

**常見用途**：描述演算法的**最壞情況（worst case）**時間複雜度。

### 2.2 Big-Ω：漸進下界（Asymptotic Lower Bound）

**定義**：f(n) = Ω(g(n)) 若且唯若存在正常數 c 和 n₀，使得對所有 n ≥ n₀：
```
0 ≤ c·g(n) ≤ f(n)
```

**意義**：f(n) 的成長速度「至少」和 g(n) 一樣快。

**常見用途**：描述演算法的**最佳情況（best case）**或問題的**下界（lower bound）**。

### 2.3 Big-Θ：緊密界限（Tight Bound）

**定義**：f(n) = Θ(g(n)) 若且唯若 f(n) = O(g(n)) 且 f(n) = Ω(g(n))

**意義**：f(n) 的成長速度「恰好」和 g(n) 相同（忽略常數因子）。

### 2.4 小 o 與小 ω（非緊界限）

| 符號 | 定義 | 意義 |
|------|------|------|
| o(g(n)) | lim(n→∞) f(n)/g(n) = 0 | f(n) 成長**嚴格慢於** g(n) |
| ω(g(n)) | lim(n→∞) f(n)/g(n) = ∞ | f(n) 成長**嚴格快於** g(n) |

## 3. 常見複雜度排序

```
O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)
```

## 4. 複雜度分析技巧

### 4.1 加法規則（Addition Rule）
```
O(f(n)) + O(g(n)) = O(max(f(n), g(n)))
```
例：O(n²) + O(n) = O(n²)

### 4.2 乘法規則（Multiplication Rule）
```
O(f(n)) × O(g(n)) = O(f(n) × g(n))
```
例：O(n) × O(log n) = O(n log n)

### 4.3 常見迴圈分析

| 迴圈結構 | 複雜度 |
|----------|--------|
| `for i in range(n)` | O(n) |
| `for i in range(n): for j in range(n)` | O(n²) |
| `for i in range(n): for j in range(i)` | O(n²) |
| `while n > 0: n = n // 2` | O(log n) |

## 5. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `complexity_examples.py` | 各種複雜度的程式碼範例 |
| `complexity_comparison.py` | 複雜度成長率比較與視覺化 |

## 6. 相關練習題目

### LeetCode 相關
複雜度分析是基礎技能，幾乎所有題目都需要。以下是適合練習分析的題目：

| 題號 | 題目 | 練習重點 |
|------|------|----------|
| 1 | Two Sum | O(n²) vs O(n) 解法比較 |
| 704 | Binary Search | O(log n) 分析 |
| 912 | Sort an Array | 各種排序複雜度 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 證明 3n² + 2n + 1 = Θ(n²) |
| 111 | 交大資工 | 比較 O、Ω、Θ 的定義差異 |
| 111 | 清大資工 | 分析巢狀迴圈的時間複雜度 |
| 110 | 台大資工 | 證明 log(n!) = Θ(n log n) |

## 7. 重要定理

### 7.1 對數性質
- log(ab) = log(a) + log(b)
- log(aᵇ) = b·log(a)
- logₐ(n) = logᵦ(n) / logᵦ(a)（換底公式）
- **所有對數在漸進分析中等價**：O(log₂ n) = O(ln n) = O(log₁₀ n)

### 7.2 Stirling 近似
```
n! ≈ √(2πn) × (n/e)ⁿ
log(n!) = Θ(n log n)
```

### 7.3 等比級數
```
1 + r + r² + ... + rⁿ = (rⁿ⁺¹ - 1)/(r - 1)

當 r > 1：O(rⁿ)
當 r = 1：O(n)
當 r < 1：O(1)
```

## 8. 延伸閱讀

- CLRS Chapter 3: Growth of Functions
- 本 repo `/01-algorithm-foundations/02-recurrence-relations`（遞迴關係式）
