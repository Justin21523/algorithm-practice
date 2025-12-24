# 比較排序（Comparison Sorts）

## 1. 概述（Overview）

比較排序是透過「比較元素大小」來決定順序的排序演算法。理論上，任何基於比較的排序演算法，其最壞情況時間複雜度下界為 **Ω(n log n)**。

## 2. 四大經典比較排序

### 2.1 插入排序（Insertion Sort）

**核心思想**：將元素逐一插入已排序的部分。

**特性**：
- 時間複雜度：最佳 O(n)，平均/最壞 O(n²)
- 空間複雜度：O(1)（原地排序）
- **穩定排序（Stable）**
- 適合小規模或近乎有序的資料

**演算法**：
```
for i = 1 to n-1:
    key = A[i]
    j = i - 1
    while j >= 0 and A[j] > key:
        A[j+1] = A[j]
        j = j - 1
    A[j+1] = key
```

**分析**：
- 最佳情況：已排序，每個元素只比較 1 次 → O(n)
- 最壞情況：逆序，第 i 個元素需比較 i 次 → 1+2+...+(n-1) = O(n²)

### 2.2 合併排序（Merge Sort）

**核心思想**：分治法（Divide and Conquer）—— 分割、排序、合併。

**特性**：
- 時間複雜度：**所有情況都是 O(n log n)**
- 空間複雜度：O(n)（需要額外空間）
- **穩定排序（Stable）**
- 適合外部排序（External Sort）

**演算法**：
```
MergeSort(A, left, right):
    if left < right:
        mid = (left + right) / 2
        MergeSort(A, left, mid)      # T(n/2)
        MergeSort(A, mid+1, right)   # T(n/2)
        Merge(A, left, mid, right)   # O(n)
```

**遞迴式**：T(n) = 2T(n/2) + O(n) → **O(n log n)**（主定理 Case 2）

### 2.3 快速排序（Quick Sort）

**核心思想**：選擇樞紐（pivot），分割成小於和大於樞紐的兩部分。

**特性**：
- 時間複雜度：平均 O(n log n)，最壞 O(n²)
- 空間複雜度：O(log n)（遞迴堆疊）
- **不穩定排序（Unstable）**
- 實務上常數因子小，cache 效率高

**演算法**：
```
QuickSort(A, low, high):
    if low < high:
        pivot_idx = Partition(A, low, high)
        QuickSort(A, low, pivot_idx - 1)
        QuickSort(A, pivot_idx + 1, high)

Partition(A, low, high):
    pivot = A[high]
    i = low - 1
    for j = low to high - 1:
        if A[j] <= pivot:
            i = i + 1
            swap(A[i], A[j])
    swap(A[i+1], A[high])
    return i + 1
```

**分析**：
- 最佳/平均：T(n) = 2T(n/2) + O(n) → O(n log n)
- 最壞（已排序）：T(n) = T(n-1) + O(n) → O(n²)
- **隨機化樞紐選擇**可達到期望 O(n log n)

### 2.4 堆積排序（Heap Sort）

**核心思想**：利用最大堆（Max-Heap）性質，反覆取出最大值。

**特性**：
- 時間複雜度：**所有情況都是 O(n log n)**
- 空間複雜度：O(1)（原地排序）
- **不穩定排序（Unstable）**
- 不需要額外空間，但 cache 效率較差

**演算法**：
```
HeapSort(A):
    BuildMaxHeap(A)           # O(n)
    for i = n-1 downto 1:
        swap(A[0], A[i])      # 最大值放到最後
        heapSize = heapSize - 1
        MaxHeapify(A, 0)      # O(log n)
```

**BuildMaxHeap 分析**：
- 直觀上界：n 個元素各做 O(log n) → O(n log n)
- 精確分析：O(n)（大部分節點在底層，heapify 成本低）

## 3. 排序演算法比較

| 演算法 | 最佳 | 平均 | 最壞 | 空間 | 穩定 | 特點 |
|--------|------|------|------|------|------|------|
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | ✓ | 小規模最佳 |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✓ | 穩定保證 |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ✗ | 實務最快 |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ | 原地 + 保證 |

## 4. 選擇排序演算法的考量

### 4.1 資料規模
- **小規模（n < 50）**：Insertion Sort（常數因子小）
- **中大規模**：Quick Sort（平均最快）
- **需要保證最壞情況**：Merge Sort 或 Heap Sort

### 4.2 穩定性需求
- **需要穩定**：Merge Sort、Insertion Sort
- **不需穩定**：Quick Sort、Heap Sort

### 4.3 空間限制
- **嚴格 O(1)**：Heap Sort、Insertion Sort
- **可接受 O(n)**：Merge Sort
- **可接受 O(log n)**：Quick Sort

### 4.4 資料特性
- **近乎有序**：Insertion Sort（接近 O(n)）
- **完全隨機**：Quick Sort
- **外部排序（磁碟）**：Merge Sort

## 5. 混合排序策略

### 5.1 Introsort（內省排序）
- 開始使用 Quick Sort
- 當遞迴深度超過 2×log n 時，切換到 Heap Sort
- 小規模時切換到 Insertion Sort
- **C++ STL sort() 的實作方式**

### 5.2 Timsort
- 結合 Merge Sort 和 Insertion Sort
- 利用資料中的「自然有序段（run）」
- **Python sort() 和 Java Arrays.sort() 的實作方式**

## 6. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `insertion_sort.py` | 插入排序實作與分析 |
| `merge_sort.py` | 合併排序實作（遞迴與迭代版） |
| `quick_sort.py` | 快速排序實作（含隨機化版本） |
| `heap_sort.py` | 堆積排序實作 |
| `sorting_comparison.py` | 四種排序的效能比較 |

## 7. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 912 | Sort an Array | Medium | 實作各種排序 |
| 148 | Sort List | Medium | 鏈結串列 Merge Sort |
| 75 | Sort Colors | Medium | 三向切分 Quick Sort |
| 215 | Kth Largest Element | Medium | Quick Select |
| 347 | Top K Frequent Elements | Medium | Heap / Quick Select |
| 56 | Merge Intervals | Medium | 排序應用 |
| 179 | Largest Number | Medium | 自訂比較排序 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析 Quick Sort 最壞情況，如何避免？ |
| 112 | 交大資工 | 比較四種 O(n log n) 排序的優缺點 |
| 111 | 台大資工 | 證明 Merge Sort 是穩定排序 |
| 111 | 清大資工 | 寫出 Heap Sort 並分析 BuildMaxHeap 複雜度 |
| 110 | 成大資工 | 為何 Quick Sort 平均比 Merge Sort 快？ |
| 110 | 中央資工 | 比較 Insertion Sort 與 Selection Sort |

## 8. 經典考題方向

1. **手寫排序過程**：給定陣列，寫出每輪結果
2. **複雜度分析**：推導遞迴式、分析最佳/最壞情況
3. **穩定性證明**：說明為何某排序穩定/不穩定
4. **改良方案**：如何改進 Quick Sort 避免最壞情況
5. **應用題**：選擇適合的排序演算法並說明原因

## 9. 延伸閱讀

- CLRS Chapter 2: Getting Started (Insertion Sort)
- CLRS Chapter 6: Heapsort
- CLRS Chapter 7: Quicksort
- CLRS Chapter 8.1: Lower Bounds for Sorting
- 本 repo `/02-sorting-and-order-statistics/04-sorting-lower-bound`（排序下界）
