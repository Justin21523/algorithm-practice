# 選擇演算法（Selection Algorithms）

## 1. 概述（Overview）

選擇問題（Selection Problem）：在 n 個元素中找出**第 k 小**的元素。

**特殊情況**：
- k = 1：最小值
- k = n：最大值
- k = ⌈n/2⌉：中位數（Median）

**為何需要選擇演算法？**
- 排序後取第 k 個需要 O(n log n)
- 選擇演算法可以達到 **O(n)**

## 2. 基本方法

### 2.1 排序法

```python
def select_by_sort(arr, k):
    return sorted(arr)[k-1]
```

- 時間複雜度：O(n log n)
- 簡單但不是最優

### 2.2 堆積法（Heap Method）

使用最小堆（找第 k 小）或最大堆（找第 k 大）：

```python
import heapq
def select_by_heap(arr, k):
    # 方法一：建堆後 pop k 次，O(n + k log n)
    heap = arr.copy()
    heapq.heapify(heap)  # O(n)
    for _ in range(k-1):
        heapq.heappop(heap)  # O(log n)
    return heap[0]
```

- 時間複雜度：O(n + k log n)
- 當 k 很小時（如 k = O(1)），接近 O(n)

## 3. Quick Select（隨機化選擇）

### 3.1 核心思想

基於 Quick Sort 的分割（Partition），但只遞迴需要的那一半。

### 3.2 演算法

```
QuickSelect(A, k):
    if len(A) == 1:
        return A[0]

    pivot = random.choice(A)
    left = [x for x in A if x < pivot]
    middle = [x for x in A if x == pivot]
    right = [x for x in A if x > pivot]

    if k <= len(left):
        return QuickSelect(left, k)
    elif k <= len(left) + len(middle):
        return pivot
    else:
        return QuickSelect(right, k - len(left) - len(middle))
```

### 3.3 複雜度分析

- **期望時間**：O(n)
  - 期望每次分割去掉一半元素
  - T(n) = T(n/2) + O(n) → O(n)
- **最壞時間**：O(n²)（每次分割不平衡）
- **空間複雜度**：O(log n) 期望（遞迴深度）

### 3.4 為何是 O(n)？

期望分析：
```
T(n) ≤ T(3n/4) + cn  （期望至少去掉 1/4）
     = cn + (3/4)cn + (9/16)cn + ...
     = cn × (1 + 3/4 + 9/16 + ...)
     = cn × 4
     = O(n)
```

## 4. Median of Medians（中位數的中位數）

### 4.1 核心思想

選擇一個「好的」樞紐，保證分割平衡，達到**最壞情況 O(n)**。

### 4.2 演算法

```
MedianOfMedians(A, k):
    if len(A) <= 5:
        return sorted(A)[k-1]

    // 步驟 1：分成 5 個一組
    groups = [A[i:i+5] for i in range(0, len(A), 5)]

    // 步驟 2：找每組的中位數
    medians = [sorted(g)[len(g)//2] for g in groups]

    // 步驟 3：遞迴找中位數的中位數
    pivot = MedianOfMedians(medians, len(medians)//2 + 1)

    // 步驟 4：以 pivot 分割
    left = [x for x in A if x < pivot]
    middle = [x for x in A if x == pivot]
    right = [x for x in A if x > pivot]

    // 步驟 5：遞迴選擇
    if k <= len(left):
        return MedianOfMedians(left, k)
    elif k <= len(left) + len(middle):
        return pivot
    else:
        return MedianOfMedians(right, k - len(left) - len(middle))
```

### 4.3 為何分成 5 組？

**關鍵**：保證 pivot 至少排除約 30% 的元素。

分析：
- 有 ⌈n/5⌉ 個組，每組 5 個元素
- medians 的中位數 pivot 至少大於一半的中位數
- 這些較小的中位數各自至少小於 3 個元素（含自己）
- 所以 pivot 至少大於約 3n/10 個元素
- 同理，pivot 至少小於約 3n/10 個元素

最壞情況遞迴至多在 7n/10 個元素上。

### 4.4 複雜度分析

```
T(n) = T(n/5) + T(7n/10) + O(n)
```

令 T(n) ≤ cn：
```
T(n) ≤ cn/5 + 7cn/10 + an
     = 9cn/10 + an
     ≤ cn  當 c ≥ 10a
```

**時間複雜度：Θ(n)**（最壞情況保證）

### 4.5 為何不分成 3 組？

若分成 3 組：
```
T(n) = T(n/3) + T(2n/3) + O(n)
```

1/3 + 2/3 = 1，無法收斂到 O(n)，結果是 O(n log n)。

## 5. 演算法比較

| 演算法 | 平均 | 最壞 | 空間 | 特點 |
|--------|------|------|------|------|
| 排序法 | O(n log n) | O(n log n) | O(1)~O(n) | 簡單 |
| 堆積法 | O(n + k log n) | O(n + k log n) | O(n) | k 小時好 |
| Quick Select | **O(n)** | O(n²) | O(log n) | 實務首選 |
| Median of Medians | O(n) | **O(n)** | O(log n) | 理論最優 |

## 6. 實務應用

### 6.1 找第 k 大/小元素
- LeetCode 215: Kth Largest Element

### 6.2 找中位數
- 串流資料的中位數
- 統計分析

### 6.3 Top-K 問題
- 找前 k 大元素（搭配 Heap 或 Quick Select）

### 6.4 Percentile 計算
- 找第 p 百分位數

## 7. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `quick_select.py` | Quick Select 實作 |
| `median_of_medians.py` | Median of Medians 實作 |
| `selection_demo.py` | 選擇演算法比較展示 |

## 8. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 215 | Kth Largest Element in an Array | Medium | Quick Select |
| 347 | Top K Frequent Elements | Medium | 選擇 + 雜湊 |
| 973 | K Closest Points to Origin | Medium | Quick Select |
| 703 | Kth Largest Element in a Stream | Easy | Heap 方法 |
| 295 | Find Median from Data Stream | Hard | 雙堆方法 |
| 4 | Median of Two Sorted Arrays | Hard | 二分搜尋 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 說明 Quick Select 的期望時間複雜度 |
| 112 | 交大資工 | Median of Medians 為何分成 5 組？ |
| 111 | 台大資工 | 分析選擇問題的下界 |
| 111 | 清大資工 | 實作找第 k 小元素的 O(n) 演算法 |
| 110 | 成大資工 | 比較排序法與選擇演算法的效率 |

## 9. 重要觀念

### 9.1 選擇問題的下界

**Ω(n)**：必須至少檢查每個元素一次，才能確定第 k 小。

### 9.2 Quick Select vs Quick Sort

| 特性 | Quick Sort | Quick Select |
|------|------------|--------------|
| 目標 | 排序所有元素 | 找單一元素 |
| 遞迴 | 左右兩邊都遞迴 | 只遞迴一邊 |
| 時間 | O(n log n) 平均 | O(n) 平均 |

### 9.3 為何實務上常用 Quick Select？

- 常數因子小
- 平均情況表現好
- 程式簡單
- Median of Medians 雖有最壞保證，但常數因子較大

## 10. 延伸閱讀

- CLRS Chapter 9: Medians and Order Statistics
- Introselect：結合 Quick Select 與 Median of Medians
- 本 repo `/02-sorting-and-order-statistics/01-comparison-sorts`（Quick Sort）
