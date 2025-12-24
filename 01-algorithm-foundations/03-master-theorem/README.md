# 主定理（Master Theorem）

## 1. 概述（Overview）

主定理是求解分治法（Divide and Conquer）遞迴式的強力工具。對於形如：

```
T(n) = a·T(n/b) + f(n)
```

的遞迴式，主定理可以快速判斷其漸進複雜度，而不需要展開遞迴或畫遞迴樹。

## 2. 主定理的三種情況

設 T(n) = a·T(n/b) + f(n)，其中 a ≥ 1, b > 1

令 **臨界指數（critical exponent）** = log_b(a)

### Case 1：f(n) 比較小（多項式地小於 n^(log_b(a))）

若 f(n) = O(n^(log_b(a) - ε))，其中 ε > 0

則：**T(n) = Θ(n^(log_b(a)))**

**直觀理解**：葉節點的工作量主導（leaf-heavy tree）

### Case 2：f(n) 與 n^(log_b(a)) 相當

若 f(n) = Θ(n^(log_b(a)) × log^k(n))，其中 k ≥ 0

則：**T(n) = Θ(n^(log_b(a)) × log^(k+1)(n))**

特別地，當 k = 0（即 f(n) = Θ(n^(log_b(a)))）時：

**T(n) = Θ(n^(log_b(a)) × log n)**

**直觀理解**：每層工作量大致相同（balanced tree）

### Case 3：f(n) 比較大（多項式地大於 n^(log_b(a))）

若 f(n) = Ω(n^(log_b(a) + ε))，其中 ε > 0，且
滿足「正則條件（regularity condition）」：a·f(n/b) ≤ c·f(n)，其中 c < 1

則：**T(n) = Θ(f(n))**

**直觀理解**：根節點的工作量主導（root-heavy tree）

## 3. 記憶技巧

```
比較 f(n) 與 n^(log_b(a))：

f(n) << n^(log_b(a))  →  Case 1: T(n) = Θ(n^(log_b(a)))  [葉主導]
f(n) ≈  n^(log_b(a))  →  Case 2: T(n) = Θ(n^(log_b(a)) × log n)  [均衡]
f(n) >> n^(log_b(a))  →  Case 3: T(n) = Θ(f(n))  [根主導]
```

## 4. 經典範例

### 範例 1：T(n) = 2T(n/2) + n（Merge Sort）

- a = 2, b = 2
- log_b(a) = log₂(2) = 1
- f(n) = n = Θ(n¹)
- n^(log_b(a)) = n¹ = n
- f(n) = Θ(n^(log_b(a)))

**Case 2**（k=0）：T(n) = Θ(n × log n) = **Θ(n log n)**

### 範例 2：T(n) = T(n/2) + 1（Binary Search）

- a = 1, b = 2
- log_b(a) = log₂(1) = 0
- f(n) = 1 = Θ(n⁰)
- n^(log_b(a)) = n⁰ = 1
- f(n) = Θ(n^(log_b(a)))

**Case 2**（k=0）：T(n) = Θ(1 × log n) = **Θ(log n)**

### 範例 3：T(n) = 9T(n/3) + n（某分治演算法）

- a = 9, b = 3
- log_b(a) = log₃(9) = 2
- f(n) = n = O(n¹)
- n^(log_b(a)) = n²
- f(n) = n = O(n^(2-1)) = O(n^(log_b(a) - ε))，其中 ε = 1

**Case 1**：T(n) = **Θ(n²)**

### 範例 4：T(n) = 3T(n/4) + n log n

- a = 3, b = 4
- log_b(a) = log₄(3) ≈ 0.793
- f(n) = n log n
- n^(log_b(a)) ≈ n^0.793
- f(n) = n log n = Ω(n^(0.793 + ε))

檢查正則條件：3 × (n/4)log(n/4) ≤ (3/4) × n log n（成立）

**Case 3**：T(n) = **Θ(n log n)**

### 範例 5：T(n) = 4T(n/2) + n²（某矩陣演算法）

- a = 4, b = 2
- log_b(a) = log₂(4) = 2
- f(n) = n²
- n^(log_b(a)) = n²
- f(n) = Θ(n^(log_b(a)))

**Case 2**（k=0）：T(n) = **Θ(n² log n)**

### 範例 6：T(n) = 7T(n/2) + n²（Strassen 矩陣乘法）

- a = 7, b = 2
- log_b(a) = log₂(7) ≈ 2.807
- f(n) = n²
- n^(log_b(a)) ≈ n^2.807
- f(n) = n² = O(n^(2.807 - ε))，其中 ε ≈ 0.807

**Case 1**：T(n) = **Θ(n^(log₂7))** ≈ Θ(n^2.807)

## 5. 主定理不適用的情況

### 情況 1：f(n) 不是多項式差距

T(n) = 2T(n/2) + n/log n

- log_b(a) = 1，n^(log_b(a)) = n
- f(n) = n/log n
- f(n) 與 n 相差僅 log n 倍，不是多項式差距

**無法使用主定理**，需用其他方法（如 Akra-Bazzi 定理）

### 情況 2：a < 1

T(n) = (1/2)T(n/2) + n

主定理要求 a ≥ 1，此式不適用

### 情況 3：不規則的子問題大小

T(n) = T(n/2) + T(n/3) + n

子問題大小不一致，主定理不適用

## 6. 常見遞迴式速查表（使用主定理）

| 遞迴式 | a | b | log_b(a) | f(n) | Case | T(n) |
|--------|---|---|----------|------|------|------|
| T(n) = T(n/2) + 1 | 1 | 2 | 0 | 1 | 2 | Θ(log n) |
| T(n) = T(n/2) + n | 1 | 2 | 0 | n | 3 | Θ(n) |
| T(n) = 2T(n/2) + 1 | 2 | 2 | 1 | 1 | 1 | Θ(n) |
| T(n) = 2T(n/2) + n | 2 | 2 | 1 | n | 2 | Θ(n log n) |
| T(n) = 2T(n/2) + n² | 2 | 2 | 1 | n² | 3 | Θ(n²) |
| T(n) = 4T(n/2) + n | 4 | 2 | 2 | n | 1 | Θ(n²) |
| T(n) = 4T(n/2) + n² | 4 | 2 | 2 | n² | 2 | Θ(n² log n) |
| T(n) = 4T(n/2) + n³ | 4 | 2 | 2 | n³ | 3 | Θ(n³) |
| T(n) = 3T(n/2) + n | 3 | 2 | 1.585 | n | 1 | Θ(n^1.585) |
| T(n) = 7T(n/2) + n² | 7 | 2 | 2.807 | n² | 1 | Θ(n^2.807) |

## 7. 解題步驟

1. **識別參數**：找出 a（子問題數）、b（縮小因子）、f(n)（合併成本）
2. **計算臨界指數**：log_b(a)
3. **比較 f(n) 與 n^(log_b(a))**：
   - 若 f(n) 多項式地小於 → Case 1
   - 若 f(n) 與其相當（差 log^k n 倍）→ Case 2
   - 若 f(n) 多項式地大於 → Case 3（記得檢查正則條件）
4. **套用公式得出結果**

## 8. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `master_theorem_solver.py` | 主定理自動判斷工具 |
| `master_theorem_examples.py` | 各 Case 的程式碼驗證 |

## 9. 相關練習題目

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 用主定理求解 T(n) = 4T(n/2) + n² |
| 112 | 交大資工 | 判斷哪些遞迴式可用主定理 |
| 111 | 台大資工 | T(n) = 3T(n/4) + n log n 的複雜度 |
| 111 | 清大資工 | 比較 T(n) = 2T(n/2) + n 與 T(n) = 2T(n/2) + n² |
| 110 | 成大資工 | Strassen 矩陣乘法複雜度分析 |
| 110 | 中央資工 | 解釋主定理三種情況的直觀意義 |

### 練習題

**題目 1**：用主定理求解 T(n) = 8T(n/2) + n²

<details>
<summary>解答</summary>

- a = 8, b = 2
- log_b(a) = log₂(8) = 3
- f(n) = n² = O(n^(3-1)) = O(n^(log_b(a) - ε))，ε = 1
- **Case 1**：T(n) = Θ(n³)

</details>

**題目 2**：用主定理求解 T(n) = 2T(n/4) + √n

<details>
<summary>解答</summary>

- a = 2, b = 4
- log_b(a) = log₄(2) = 0.5
- f(n) = √n = n^0.5 = Θ(n^(log_b(a)))
- **Case 2**（k=0）：T(n) = Θ(√n × log n)

</details>

**題目 3**：為何 T(n) = 2T(n/2) + n log n 無法直接用主定理？

<details>
<summary>解答</summary>

- log_b(a) = 1，n^(log_b(a)) = n
- f(n) = n log n
- f(n)/n^(log_b(a)) = log n
- log n 不是多項式（不是 n^ε 的形式）
- 因此 f(n) 與 n 的差距不是「多項式差距」
- 無法套用主定理

答案：T(n) = Θ(n log² n)（需用其他方法證明）

</details>

## 10. 延伸閱讀

- CLRS Chapter 4.5: The Master Method
- Akra-Bazzi Theorem（主定理的推廣）
- 本 repo `/01-algorithm-foundations/02-recurrence-relations`（遞迴關係式）
