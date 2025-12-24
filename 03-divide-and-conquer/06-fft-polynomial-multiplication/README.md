# FFT 多項式乘法（FFT Polynomial Multiplication）

## 1. 概述（Overview）

**快速傅立葉變換（Fast Fourier Transform, FFT）** 是分治法最精妙的應用之一，將多項式乘法從 O(n²) 加速到 O(n log n)。

**應用領域**：
- 信號處理（signal processing）
- 影像處理（image processing）
- 大整數乘法（big integer multiplication）
- 密碼學（cryptography）
- 資料壓縮（data compression）

## 2. 多項式乘法問題

### 2.1 問題定義

給定兩個多項式：
- A(x) = a₀ + a₁x + a₂x² + ... + aₙ₋₁xⁿ⁻¹
- B(x) = b₀ + b₁x + b₂x² + ... + bₙ₋₁xⁿ⁻¹

求 C(x) = A(x) × B(x)

### 2.2 暴力法

```python
def multiply_polynomials_naive(A, B):
    n = len(A) + len(B) - 1
    C = [0] * n
    for i in range(len(A)):
        for j in range(len(B)):
            C[i + j] += A[i] * B[j]
    return C
```

**時間複雜度**：O(n²)

### 2.3 關鍵觀察

多項式有兩種表示法：
1. **係數表示（Coefficient Representation）**：[a₀, a₁, ..., aₙ₋₁]
2. **點值表示（Point-Value Representation）**：{(x₀, y₀), (x₁, y₁), ...}

**重要性質**：
- 點值表示下，兩多項式相乘只需 O(n)！
- C(xᵢ) = A(xᵢ) × B(xᵢ)

## 3. FFT 的核心思想

### 3.1 轉換策略

```
係數表示 A, B
    ↓ FFT (O(n log n))
點值表示 A, B
    ↓ 逐點相乘 (O(n))
點值表示 C
    ↓ Inverse FFT (O(n log n))
係數表示 C
```

**總時間複雜度**：O(n log n)

### 3.2 選擇特殊的點

FFT 的關鍵：使用 **n 次單位根（n-th roots of unity）** 作為求值點

ωₙ = e^(2πi/n) = cos(2π/n) + i·sin(2π/n)

n 次單位根的性質：
- ωₙⁿ = 1
- ωₙᵏ 對於 k = 0, 1, ..., n-1 都不同
- 折半引理：ω₂ₙ²ᵏ = ωₙᵏ
- 消去引理：ω₂ₙⁿ⁺ᵏ = -ω₂ₙᵏ

## 4. FFT 演算法

### 4.1 分治策略

將多項式按奇偶項分解：

A(x) = (a₀ + a₂x² + a₄x⁴ + ...) + x(a₁ + a₃x² + a₅x⁴ + ...)
     = A_even(x²) + x·A_odd(x²)

### 4.2 Cooley-Tukey 演算法

```
FFT(A, n, ω):
    if n == 1:
        return A

    A_even = [a₀, a₂, a₄, ...]
    A_odd = [a₁, a₃, a₅, ...]

    y_even = FFT(A_even, n/2, ω²)
    y_odd = FFT(A_odd, n/2, ω²)

    for k = 0 to n/2 - 1:
        y[k] = y_even[k] + ωᵏ · y_odd[k]
        y[k + n/2] = y_even[k] - ωᵏ · y_odd[k]

    return y
```

### 4.3 複雜度分析

遞迴式：T(n) = 2T(n/2) + O(n)

使用主定理：**T(n) = O(n log n)**

## 5. 逆 FFT（Inverse FFT）

### 5.1 定義

將點值表示轉回係數表示

### 5.2 關鍵觀察

IFFT 與 FFT 幾乎相同，只需：
1. 將 ω 換成 ω⁻¹
2. 結果除以 n

```python
def ifft(y):
    n = len(y)
    # 使用 ω⁻¹ = e^(-2πi/n)
    result = fft(y, inverse=True)
    return [x / n for x in result]
```

## 6. 實作細節

### 6.1 Padding

確保 n 是 2 的冪次：

```python
def next_power_of_2(n):
    return 1 << (n - 1).bit_length()
```

### 6.2 位元反轉（Bit-Reversal）

迭代版 FFT 需要重排輸入：

```python
def bit_reverse(x, bits):
    result = 0
    for i in range(bits):
        if x & (1 << i):
            result |= 1 << (bits - 1 - i)
    return result
```

### 6.3 迭代版 FFT

```python
def fft_iterative(A):
    n = len(A)
    bits = n.bit_length() - 1

    # 位元反轉重排
    for i in range(n):
        j = bit_reverse(i, bits)
        if i < j:
            A[i], A[j] = A[j], A[i]

    # 蝴蝶運算（Butterfly）
    length = 2
    while length <= n:
        angle = 2 * pi / length
        wlen = complex(cos(angle), sin(angle))

        for i in range(0, n, length):
            w = 1
            for j in range(length // 2):
                u = A[i + j]
                v = A[i + j + length // 2] * w
                A[i + j] = u + v
                A[i + j + length // 2] = u - v
                w *= wlen

        length *= 2

    return A
```

## 7. 應用：大整數乘法

### 7.1 Karatsuba 演算法

O(n^1.585) - 但需要遞迴開銷

### 7.2 FFT 方法

將整數視為多項式（每位數字是係數），用 FFT 乘法

例如：123 × 456
- A = [3, 2, 1]（低位在前）
- B = [6, 5, 4]
- C = FFT 乘法得到 [18, 27, 28, 13, 4]
- 處理進位得到 56088

**時間複雜度**：O(n log n)

## 8. 數論變換（NTT）

### 8.1 問題

FFT 使用複數，有浮點誤差

### 8.2 解決方案

在有限域（finite field）中操作，使用「原根（primitive root）」取代複數根

適用於需要精確整數結果的場合（如密碼學）

## 9. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `fft_polynomial.py` | FFT、IFFT 實作與多項式乘法 |

## 10. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 43 | Multiply Strings | Medium | 大整數乘法（可用 FFT 優化）|

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析 FFT 的時間複雜度 |
| 111 | 交大資工 | 解釋 FFT 如何加速多項式乘法 |
| 110 | 台大資工 | 單位根的性質與 FFT 的關係 |

## 11. 重要觀念

### 11.1 FFT 的意義

1. **計算突破**：從 O(n²) 到 O(n log n)
2. **跨領域影響**：改變了信號處理、科學計算等領域
3. **分治思想的典範**：展示了「聰明選擇分割點」的威力

### 11.2 何時使用 FFT

- 多項式乘法
- 卷積運算（convolution）
- 大整數乘法
- 頻譜分析
- 字串匹配（某些情況）

### 11.3 注意事項

1. **浮點誤差**：需要適當處理
2. **N 必須是 2 的冪**：需要 padding
3. **常數因子**：小 n 時暴力法可能更快

## 12. 延伸閱讀

- CLRS Chapter 30: Polynomials and the FFT
- Introduction to Algorithms (FFT 章節)
- 本 repo `/11-numerical-and-geometry` 數值演算法相關
