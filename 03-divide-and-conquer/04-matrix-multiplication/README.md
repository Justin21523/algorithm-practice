# 矩陣乘法（Matrix Multiplication）

## 1. 概述（Overview）

矩陣乘法是計算機科學中的基本運算，應用於：
- 圖形學（graphics）
- 機器學習（machine learning）
- 科學計算（scientific computing）
- 密碼學（cryptography）

本單元介紹：
1. **標準演算法**：O(n³)
2. **分治法版本**：O(n³)（但為 Strassen 鋪路）
3. **Strassen 演算法**：O(n^2.81)

## 2. 矩陣乘法定義

給定兩個 n × n 矩陣 A 和 B，其乘積 C = A × B 定義為：

```
C[i][j] = Σ A[i][k] × B[k][j]  for k = 1 to n
```

**視覺化**：
```
    A           ×          B           =          C
[ a11 a12 ]       [ b11 b12 ]       [ c11 c12 ]
[ a21 a22 ]       [ b21 b22 ]       [ c21 c22 ]

c11 = a11×b11 + a12×b21
c12 = a11×b12 + a12×b22
c21 = a21×b11 + a22×b21
c22 = a21×b12 + a22×b22
```

## 3. 標準演算法（Naive Algorithm）

### 3.1 演算法

```python
def matrix_multiply_naive(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C
```

### 3.2 複雜度分析

- **時間複雜度**：O(n³)
  - 三層迴圈，每層 n 次
- **空間複雜度**：O(n²)（結果矩陣）

### 3.3 實際運算次數

- **乘法次數**：n³
- **加法次數**：n³ - n²（或 n²(n-1)）

## 4. 分治法版本（Divide and Conquer）

### 4.1 思路

將 n × n 矩陣分割成四個 n/2 × n/2 的子矩陣：

```
A = [ A11  A12 ]     B = [ B11  B12 ]
    [ A21  A22 ]         [ B21  B22 ]

C = A × B = [ C11  C12 ]
            [ C21  C22 ]

其中：
C11 = A11×B11 + A12×B21
C12 = A11×B12 + A12×B22
C21 = A21×B11 + A22×B21
C22 = A21×B12 + A22×B22
```

### 4.2 遞迴式

```
T(n) = 8T(n/2) + Θ(n²)
```

- **8T(n/2)**：8 次矩陣乘法（大小 n/2）
- **Θ(n²)**：4 次矩陣加法（各 n²/4 元素）

### 4.3 複雜度分析

使用主定理：
- a = 8, b = 2, f(n) = n²
- log₂(8) = 3
- f(n) = O(n²) = O(n^(log₂8 - ε)) where ε = 1

**Case 1**：T(n) = Θ(n^log₂8) = Θ(n³)

**結論**：分治法沒有改善！問題在於需要 **8 次**遞迴乘法。

## 5. Strassen 演算法

### 5.1 核心思想

Strassen（1969）發現可以用 **7 次乘法**（而非 8 次）完成矩陣乘法。

**關鍵**：用「額外加法」換取「減少乘法」

### 5.2 七個輔助矩陣

定義七個輔助矩陣 M1 ~ M7：

```
M1 = (A11 + A22) × (B11 + B22)
M2 = (A21 + A22) × B11
M3 = A11 × (B12 - B22)
M4 = A22 × (B21 - B11)
M5 = (A11 + A12) × B22
M6 = (A21 - A11) × (B11 + B12)
M7 = (A12 - A22) × (B21 + B22)
```

### 5.3 計算結果矩陣

```
C11 = M1 + M4 - M5 + M7
C12 = M3 + M5
C21 = M2 + M4
C22 = M1 - M2 + M3 + M6
```

### 5.4 驗證（以 C11 為例）

```
C11 = M1 + M4 - M5 + M7
    = (A11+A22)(B11+B22) + A22(B21-B11) - (A11+A12)B22 + (A12-A22)(B21+B22)

展開：
    = A11·B11 + A11·B22 + A22·B11 + A22·B22
    + A22·B21 - A22·B11
    - A11·B22 - A12·B22
    + A12·B21 + A12·B22 - A22·B21 - A22·B22

合併同類項：
    = A11·B11 + A12·B21
    = C11 ✓
```

### 5.5 遞迴式

```
T(n) = 7T(n/2) + Θ(n²)
```

- **7T(n/2)**：7 次矩陣乘法
- **Θ(n²)**：18 次矩陣加/減法

### 5.6 複雜度分析

使用主定理：
- a = 7, b = 2, f(n) = n²
- log₂(7) ≈ 2.807
- f(n) = O(n²) = O(n^(log₂7 - ε))

**Case 1**：T(n) = Θ(n^log₂7) ≈ Θ(n^2.807)

**改進**：從 n³ 降到 n^2.807！

## 6. 複雜度比較

| 演算法 | 時間複雜度 | 乘法次數（n=2） |
|--------|-----------|-----------------|
| Naive | O(n³) | 8 |
| 分治（8 次乘法） | O(n³) | 8 |
| Strassen | O(n^2.807) | 7 |
| Coppersmith-Winograd | O(n^2.376) | - |
| 目前最佳 | O(n^2.373) | - |

**理論下界**：Ω(n²)（至少要讀取所有元素）

## 7. Strassen 演算法分析

### 7.1 優點

- 漸進複雜度較低
- 對超大矩陣有顯著優勢

### 7.2 缺點

1. **常數因子大**：額外的加法運算
2. **數值穩定性較差**：加減法可能導致精度損失
3. **Cache 效率較差**：不規則的存取模式
4. **實作複雜**：遞迴邊界處理

### 7.3 實務建議

- **小矩陣**（n < 64）：用標準演算法
- **中型矩陣**：實測決定切換點
- **大型矩陣**：Strassen 有優勢

### 7.4 Crossover Point

實際上存在一個「交叉點」，小於此點標準演算法更快：

```python
def strassen_hybrid(A, B, crossover=64):
    n = len(A)
    if n <= crossover:
        return matrix_multiply_naive(A, B)
    # 使用 Strassen
    ...
```

## 8. 矩陣鏈乘積（Matrix Chain Multiplication）

這是另一個重要的矩陣乘法問題，但屬於**動態規劃**範疇。

**問題**：給定矩陣序列 A1, A2, ..., An，找最佳括號方式使乘法次數最少。

例如：A(10×30) × B(30×5) × C(5×60)
- (AB)C：10×30×5 + 10×5×60 = 1500 + 3000 = 4500
- A(BC)：30×5×60 + 10×30×60 = 9000 + 18000 = 27000

詳見 `/04-dp-dynamic-programming/04-matrix-chain-multiplication`

## 9. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `matrix_multiplication.py` | 標準、分治、Strassen 實作與比較 |

## 10. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 311 | Sparse Matrix Multiplication | Medium | 稀疏矩陣乘法 |
| 1195 | Fizz Buzz Multithreaded | Medium | 並行計算概念 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析 Strassen 演算法的時間複雜度 |
| 112 | 交大資工 | 用主定理分析分治矩陣乘法 |
| 111 | 台大資工 | Strassen 演算法的 7 個輔助矩陣 |
| 111 | 清大資工 | 比較標準與 Strassen 的交叉點 |
| 110 | 成大資工 | 矩陣乘法的下界證明 |

## 11. 重要觀念

### 11.1 為何 Strassen 重要？

1. **首次突破 n³**：證明 O(n³) 不是下界
2. **分治思想的精妙應用**：用加法換乘法
3. **啟發後續研究**：推動更快演算法的發現

### 11.2 實務中的矩陣乘法

現代實作通常使用：
- **BLAS**（Basic Linear Algebra Subprograms）
- **優化的分塊演算法**（cache-friendly）
- **GPU 加速**（CUDA, OpenCL）
- **Strassen 變體**（混合策略）

## 12. 延伸閱讀

- CLRS Chapter 4.2: Strassen's algorithm for matrix multiplication
- CLRS Chapter 15.2: Matrix-chain multiplication (DP)
- 本 repo `/04-dp-dynamic-programming/04-matrix-chain-multiplication`
