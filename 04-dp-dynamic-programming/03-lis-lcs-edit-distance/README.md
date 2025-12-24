# LIS、LCS 與 Edit Distance

## 1. 概述（Overview）

這三個問題是序列 DP 的經典代表，考試必考：
- **LIS**（Longest Increasing Subsequence）：最長遞增子序列
- **LCS**（Longest Common Subsequence）：最長共同子序列
- **Edit Distance**：編輯距離

## 2. 最長遞增子序列（LIS）

### 2.1 問題定義

給定數列，找最長的嚴格遞增子序列長度

**例子**：[10, 9, 2, 5, 3, 7, 101, 18]
- LIS = [2, 3, 7, 101] 或 [2, 5, 7, 101]
- 長度 = 4

### 2.2 DP 解法 - O(n²)

**狀態**：dp[i] = 以 nums[i] 結尾的 LIS 長度
**轉移**：dp[i] = max(dp[j] + 1) for all j < i where nums[j] < nums[i]

```python
def lis_dp(nums):
    n = len(nums)
    dp = [1] * n

    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)
```

### 2.3 二分搜尋解法 - O(n log n)

**思路**：維護一個「最小末端值」陣列

```python
def lis_binary_search(nums):
    tails = []

    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num

    return len(tails)
```

**解釋**：
- tails[i] = 長度為 i+1 的 LIS 的最小末端值
- tails 永遠保持遞增
- 可以用二分搜尋找插入位置

### 2.4 複雜度比較

| 方法 | 時間 | 空間 |
|------|------|------|
| DP | O(n²) | O(n) |
| 二分搜尋 | O(n log n) | O(n) |

## 3. 最長共同子序列（LCS）

### 3.1 問題定義

給定兩個字串，找最長的共同子序列長度

**例子**：
- A = "ABCDGH"
- B = "AEDFHR"
- LCS = "ADH"，長度 = 3

### 3.2 狀態定義

```
dp[i][j] = A 的前 i 個字元與 B 的前 j 個字元的 LCS 長度
```

### 3.3 狀態轉移

```
if A[i-1] == B[j-1]:
    dp[i][j] = dp[i-1][j-1] + 1
else:
    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```

### 3.4 實作

```python
def lcs(A, B):
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]
```

### 3.5 空間優化

```python
def lcs_optimized(A, B):
    m, n = len(A), len(B)
    if m < n:
        A, B, m, n = B, A, n, m

    dp = [0] * (n + 1)

    for i in range(1, m + 1):
        prev = 0
        for j in range(1, n + 1):
            temp = dp[j]
            if A[i-1] == B[j-1]:
                dp[j] = prev + 1
            else:
                dp[j] = max(dp[j], dp[j-1])
            prev = temp

    return dp[n]
```

### 3.6 複雜度

- 時間：O(m × n)
- 空間：O(n)（優化後）

### 3.7 回溯找 LCS 字串

```python
def lcs_string(A, B):
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    # 回溯
    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if A[i-1] == B[j-1]:
            result.append(A[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1

    return ''.join(reversed(result))
```

## 4. 編輯距離（Edit Distance）

### 4.1 問題定義

將字串 A 轉換成字串 B 所需的最少操作數

**允許的操作**：
1. 插入一個字元（Insert）
2. 刪除一個字元（Delete）
3. 替換一個字元（Replace）

**例子**：
- A = "horse"
- B = "ros"
- 編輯距離 = 3（horse → rorse → rose → ros）

### 4.2 狀態定義

```
dp[i][j] = A 的前 i 個字元變成 B 的前 j 個字元的最少操作數
```

### 4.3 狀態轉移

```
if A[i-1] == B[j-1]:
    dp[i][j] = dp[i-1][j-1]  // 不需操作
else:
    dp[i][j] = 1 + min(
        dp[i-1][j],      // 刪除 A[i-1]
        dp[i][j-1],      // 插入 B[j-1]
        dp[i-1][j-1]     // 替換 A[i-1] 為 B[j-1]
    )
```

### 4.4 初始條件

```
dp[i][0] = i  // A 的前 i 個字元變成空字串，需刪除 i 次
dp[0][j] = j  // 空字串變成 B 的前 j 個字元，需插入 j 次
```

### 4.5 實作

```python
def edit_distance(A, B):
    m, n = len(A), len(B)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # 初始化
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    # 填表
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    return dp[m][n]
```

### 4.6 複雜度

- 時間：O(m × n)
- 空間：O(m × n)，可優化到 O(n)

## 5. 相關問題

### 5.1 最長公共子字串（Longest Common Substring）

與 LCS 不同，子字串必須**連續**

```
if A[i-1] == B[j-1]:
    dp[i][j] = dp[i-1][j-1] + 1
else:
    dp[i][j] = 0  // 重新開始！
```

### 5.2 最長回文子序列（Longest Palindromic Subsequence）

轉化為：s 與 reverse(s) 的 LCS

### 5.3 不同的子序列數量

計算 T 在 S 中作為子序列出現的次數

```
if S[i-1] == T[j-1]:
    dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
else:
    dp[i][j] = dp[i-1][j]
```

## 6. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `sequence_dp.py` | LIS、LCS、Edit Distance 實作 |

## 7. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 300 | Longest Increasing Subsequence | Medium | LIS |
| 1143 | Longest Common Subsequence | Medium | LCS |
| 72 | Edit Distance | Hard | 編輯距離 |
| 583 | Delete Operation for Two Strings | Medium | LCS 變體 |
| 718 | Maximum Length of Repeated Subarray | Medium | 最長公共子陣列 |
| 516 | Longest Palindromic Subsequence | Medium | 回文子序列 |
| 115 | Distinct Subsequences | Hard | 子序列計數 |
| 1312 | Min Insertions for Palindrome | Hard | 編輯距離變體 |
| 354 | Russian Doll Envelopes | Hard | 二維 LIS |
| 673 | Number of LIS | Medium | LIS 計數 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | LCS 的 DP 解法與複雜度分析 |
| 112 | 交大資工 | Edit Distance 的狀態轉移方程 |
| 111 | 台大資工 | LIS 的 O(n log n) 解法 |
| 111 | 清大資工 | 證明 LCS 的最佳子結構 |
| 110 | 成大資工 | 實作 Edit Distance 並回溯操作序列 |

## 8. 重要觀念

### 8.1 LIS 的二分搜尋為何有效？

關鍵觀察：
- 長度相同的 LIS，末端值越小越好（給後續更多空間）
- tails 陣列維護「各長度 LIS 的最小末端值」
- tails 天然遞增，可用二分搜尋

### 8.2 LCS 與 Edit Distance 的關係

```
Edit Distance = m + n - 2 × LCS
```

這是因為：
- 把 A 不在 LCS 中的字元刪掉
- 把 B 不在 LCS 中的字元插入

### 8.3 子序列 vs 子字串

| 特性 | 子序列 | 子字串 |
|------|--------|--------|
| 連續性 | 可不連續 | 必須連續 |
| 例子 | "ACE" ⊆ "ABCDE" | "BCD" ⊆ "ABCDE" |
| DP 轉移 | max(不取, 取) | 0 或 延續 |

## 9. 延伸閱讀

- CLRS Chapter 15.4: Longest common subsequence
- 本 repo `/10-string-algorithms` 字串演算法
