# 快速排序分析（Quick Sort Analysis）

## 1. 概述（Overview）

快速排序（Quick Sort）是實務中最常用的排序演算法，由 Tony Hoare 在 1960 年發明。

**核心思想**：選擇一個 **pivot（樞紐元素）**，將陣列分割成兩部分：
- 左邊：所有元素 ≤ pivot
- 右邊：所有元素 > pivot
- 遞迴排序兩部分

**平均時間複雜度**：O(n log n)
**最壞時間複雜度**：O(n²)（可用隨機化避免）
**空間複雜度**：O(log n)（遞迴堆疊）

## 2. 演算法描述

### 2.1 基本框架

```
QuickSort(A, low, high):
    if low < high:
        // Partition：將陣列分割，回傳 pivot 的最終位置
        p = Partition(A, low, high)

        // 遞迴排序兩邊
        QuickSort(A, low, p - 1)
        QuickSort(A, p + 1, high)
```

### 2.2 Partition 過程圖示

```
初始：[3, 7, 8, 5, 2, 1, 9, 5, 4]  pivot = 4（選最後一個）

分割過程：
i = -1, j = 0

j=0: A[0]=3 < 4, i=0, swap → [3, 7, 8, 5, 2, 1, 9, 5, 4]
j=1: A[1]=7 ≥ 4, 不動
j=2: A[2]=8 ≥ 4, 不動
j=3: A[3]=5 ≥ 4, 不動
j=4: A[4]=2 < 4, i=1, swap → [3, 2, 8, 5, 7, 1, 9, 5, 4]
j=5: A[5]=1 < 4, i=2, swap → [3, 2, 1, 5, 7, 8, 9, 5, 4]
j=6: A[6]=9 ≥ 4, 不動
j=7: A[7]=5 ≥ 4, 不動

最後：swap A[i+1] 與 pivot
結果：[3, 2, 1, 4, 7, 8, 9, 5, 5]
              ↑
           pivot 位置 = 3
```

## 3. Partition 策略

### 3.1 Lomuto Partition（CLRS 教科書版本）

```python
def lomuto_partition(arr, low, high):
    """
    Lomuto 分割法
    - 選擇最後一個元素作為 pivot
    - 維護指標 i：小於 pivot 的區域右邊界
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
```

**特點**：
- 容易理解與實作
- 比較次數：n - 1
- 交換次數較多

### 3.2 Hoare Partition（原始版本）

```python
def hoare_partition(arr, low, high):
    """
    Hoare 分割法（原始版本）
    - 選擇第一個元素作為 pivot
    - 使用兩個指標從兩端向中間移動
    """
    pivot = arr[low]
    i = low - 1
    j = high + 1

    while True:
        # 從左找第一個 >= pivot 的元素
        while True:
            i += 1
            if arr[i] >= pivot:
                break

        # 從右找第一個 <= pivot 的元素
        while True:
            j -= 1
            if arr[j] <= pivot:
                break

        if i >= j:
            return j

        arr[i], arr[j] = arr[j], arr[i]
```

**特點**：
- 平均交換次數較少（約 Lomuto 的 1/3）
- 較難理解
- pivot 不一定在最終位置

### 3.3 比較

| 特性 | Lomuto | Hoare |
|------|--------|-------|
| 比較次數 | n - 1 | 約 n/2 到 n |
| 交換次數 | 較多 | 約 1/3 |
| 實作難度 | 簡單 | 較複雜 |
| pivot 位置 | 確定在 i+1 | 不確定 |
| 重複元素處理 | 較差 | 較好 |

## 4. 時間複雜度分析

### 4.1 最壞情況（Worst Case）

**發生時機**：每次 pivot 都選到最大或最小值

```
T(n) = T(n-1) + T(0) + Θ(n)
     = T(n-1) + Θ(n)
     = Θ(n²)
```

**遞迴樹**：
```
Level 0:      n              → n
Level 1:    n-1              → n-1
Level 2:    n-2              → n-2
...
Level n-1:   1               → 1

總計：n + (n-1) + (n-2) + ... + 1 = n(n+1)/2 = Θ(n²)
```

### 4.2 最佳情況（Best Case）

**發生時機**：每次 pivot 都剛好在中間

```
T(n) = 2T(n/2) + Θ(n)
```

使用主定理：a=2, b=2, f(n)=n
- log₂(2) = 1
- f(n) = Θ(n^1)
- **Case 2**: T(n) = Θ(n log n)

### 4.3 平均情況（Average Case）

**假設**：所有輸入排列等機率出現

設 T(n) 為平均比較次數：

```
T(n) = n - 1 + (1/n) × Σ[T(k-1) + T(n-k)]  for k = 1 to n
     = n - 1 + (2/n) × Σ[T(k)]  for k = 0 to n-1
```

解這個遞迴式（詳見 CLRS）：
**T(n) = 2n ln n ≈ 1.39 n log₂ n = Θ(n log n)**

**直觀理解**：
- 即使分割不完美（如 1:9），仍是 O(n log n)
- 只要每次至少切掉常數比例，深度就是 O(log n)

### 4.4 機率分析

假設每個元素等機率成為任意 rank：

- pivot 落在中間 1/2 區域的機率 = 1/2
- 期望需要 2 次分割才能得到「好的」分割
- 遞迴深度期望值 = O(log n)

## 5. 隨機化快速排序（Randomized Quick Sort）

### 5.1 策略

```python
def randomized_partition(arr, low, high):
    """隨機選擇 pivot"""
    import random
    pivot_idx = random.randint(low, high)
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    return lomuto_partition(arr, low, high)
```

### 5.2 為何有效？

- **消除最壞情況的確定性**：無論輸入如何，最壞情況都只是運氣不好
- **期望時間複雜度**：O(n log n)，與輸入順序無關
- **高機率保證**：以高機率（1 - 1/n^c）在 O(n log n) 內完成

### 5.3 其他 pivot 選擇策略

1. **Median-of-Three**：取 first, middle, last 的中位數
   ```python
   def median_of_three(arr, low, high):
       mid = (low + high) // 2
       if arr[low] > arr[mid]:
           arr[low], arr[mid] = arr[mid], arr[low]
       if arr[low] > arr[high]:
           arr[low], arr[high] = arr[high], arr[low]
       if arr[mid] > arr[high]:
           arr[mid], arr[high] = arr[high], arr[mid]
       return mid
   ```

2. **Ninther**：取三組 median-of-three 的中位數（更大資料）

## 6. 三路分割（Three-Way Partitioning）

### 6.1 Dutch National Flag 問題

當有大量重複元素時，標準 Quick Sort 效能下降。

**三路分割**：將陣列分成三部分
- 左邊：< pivot
- 中間：= pivot
- 右邊：> pivot

```python
def three_way_partition(arr, low, high):
    """
    Dutch National Flag Algorithm
    維護三個指標：
    - lt: 小於 pivot 的右邊界
    - gt: 大於 pivot 的左邊界
    - i: 當前掃描位置
    """
    pivot = arr[low]
    lt = low      # arr[low..lt-1] < pivot
    gt = high     # arr[gt+1..high] > pivot
    i = low       # arr[lt..i-1] = pivot

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i += 1
        elif arr[i] > pivot:
            arr[gt], arr[i] = arr[i], arr[gt]
            gt -= 1
        else:
            i += 1

    return lt, gt
```

### 6.2 使用三路分割的 Quick Sort

```python
def quicksort_3way(arr, low, high):
    if low < high:
        lt, gt = three_way_partition(arr, low, high)
        quicksort_3way(arr, low, lt - 1)
        quicksort_3way(arr, gt + 1, high)
```

**優點**：處理大量重複元素時，時間複雜度可達 O(n)

## 7. 尾遞迴優化（Tail Recursion Optimization）

### 7.1 問題

標準實作的遞迴深度最壞為 O(n)，可能導致堆疊溢位。

### 7.2 解決方案

總是先遞迴較小的子陣列，較大的用迴圈處理：

```python
def quicksort_tail_optimized(arr, low, high):
    while low < high:
        p = partition(arr, low, high)

        # 先處理較小的部分
        if p - low < high - p:
            quicksort_tail_optimized(arr, low, p - 1)
            low = p + 1  # 尾遞迴轉迴圈
        else:
            quicksort_tail_optimized(arr, p + 1, high)
            high = p - 1  # 尾遞迴轉迴圈
```

**效果**：保證遞迴深度 ≤ O(log n)

## 8. Quick Sort vs Merge Sort

| 特性 | Quick Sort | Merge Sort |
|------|------------|------------|
| 平均時間 | O(n log n) | O(n log n) |
| 最壞時間 | O(n²) | O(n log n) |
| 空間 | O(log n) | O(n) |
| 穩定性 | 不穩定 | 穩定 |
| Cache 效率 | 好（原地） | 較差 |
| 實務速度 | 通常較快 | 稍慢 |
| 適合場景 | 一般排序 | 需穩定、外部排序 |

**為何 Quick Sort 通常更快？**
1. 原地排序（in-place），cache 效率高
2. 內層迴圈簡單，常數因子小
3. 隨機化後幾乎沒有最壞情況

## 9. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `quick_sort_analysis.py` | Quick Sort 各版本實作與分析 |

## 10. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 912 | Sort an Array | Medium | Quick Sort 實作 |
| 215 | Kth Largest Element | Medium | Quick Select |
| 75 | Sort Colors | Medium | 三路分割 |
| 347 | Top K Frequent Elements | Medium | 部分排序 |
| 973 | K Closest Points to Origin | Medium | Quick Select 應用 |
| 324 | Wiggle Sort II | Medium | 三路分割變體 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析 Quick Sort 平均與最壞時間複雜度 |
| 112 | 交大資工 | 比較 Lomuto 與 Hoare partition |
| 111 | 台大資工 | 證明隨機化 Quick Sort 的期望時間 |
| 111 | 清大資工 | 三路分割處理重複元素 |
| 110 | 成大資工 | Quick Sort 遞迴深度分析 |
| 110 | 中央資工 | 實作 Quick Select 找第 k 小元素 |

## 11. 重要觀念

### 11.1 分治 vs Quick Sort

Quick Sort 是分治法，但「合併」步驟是空的：
- **Divide**：Partition 分割陣列
- **Conquer**：遞迴排序子陣列
- **Combine**：無需合併（原地完成）

### 11.2 實務建議

1. **小陣列**（n < 16）：切換到 Insertion Sort
2. **大量重複**：使用三路分割
3. **避免最壞情況**：隨機化或 Median-of-Three
4. **防止堆疊溢位**：尾遞迴優化

## 12. 延伸閱讀

- CLRS Chapter 7: Quicksort
- Introsort：Quick Sort + Heap Sort 混合（C++ STL 使用）
- Dual-Pivot Quick Sort（Java 使用）
- 本 repo `/02-sorting-and-order-statistics/03-selection-algorithms`（Quick Select）
