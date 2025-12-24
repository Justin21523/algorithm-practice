# 合併排序與遞迴分析（Merge Sort and Recurrences）

## 1. 概述（Overview）

合併排序是分治法的經典範例，完美展現了「分割-解決-合併」的思想。

**分治三步驟**：
1. **Divide（分割）**：將問題分成較小的子問題
2. **Conquer（解決）**：遞迴解決子問題
3. **Combine（合併）**：將子問題的解合併成原問題的解

## 2. Merge Sort 演算法

### 2.1 演算法描述

```
MergeSort(A, left, right):
    if left < right:
        mid = (left + right) / 2

        // Divide & Conquer
        MergeSort(A, left, mid)
        MergeSort(A, mid+1, right)

        // Combine
        Merge(A, left, mid, right)

Merge(A, left, mid, right):
    // 合併兩個已排序的子陣列
    // A[left..mid] 和 A[mid+1..right]
```

### 2.2 合併過程（Merge Process）

```
合併 [2, 5, 7] 和 [1, 3, 6]：

Step 1: 比較 2 和 1，取 1  → [1]
Step 2: 比較 2 和 3，取 2  → [1, 2]
Step 3: 比較 5 和 3，取 3  → [1, 2, 3]
Step 4: 比較 5 和 6，取 5  → [1, 2, 3, 5]
Step 5: 比較 7 和 6，取 6  → [1, 2, 3, 5, 6]
Step 6: 取剩餘的 7        → [1, 2, 3, 5, 6, 7]
```

### 2.3 Python 實作

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= 保持穩定性
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

## 3. 複雜度分析

### 3.1 時間複雜度

**遞迴式**：
```
T(n) = 2T(n/2) + O(n)
```

- 2T(n/2)：兩個大小為 n/2 的子問題
- O(n)：合併兩個已排序陣列

**使用主定理（Master Theorem）**：
- a = 2, b = 2, f(n) = n
- log_b(a) = log_2(2) = 1
- f(n) = Θ(n^1) = Θ(n^(log_b(a)))
- **Case 2**：T(n) = Θ(n log n)

**使用遞迴樹分析**：
```
Level 0:         n                  → n
Level 1:     n/2    n/2             → n
Level 2:   n/4 n/4 n/4 n/4          → n
...
Level log n: 1 1 1 ... 1 1 1        → n

總計：n × (log n + 1) = Θ(n log n)
```

### 3.2 空間複雜度

- **額外空間**：O(n)（用於合併）
- **遞迴深度**：O(log n)

**總空間複雜度**：O(n)

### 3.3 穩定性

**Merge Sort 是穩定的**（Stable）

關鍵：合併時使用 `<=` 而非 `<`
```python
if left[i] <= right[j]:  # 相等時取左邊，保持原順序
```

## 4. 變體與優化

### 4.1 Bottom-Up Merge Sort（迭代版）

```python
def merge_sort_iterative(arr):
    n = len(arr)
    size = 1

    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size, n)
            right = min(left + 2 * size, n)
            arr[left:right] = merge(arr[left:mid], arr[mid:right])
        size *= 2

    return arr
```

**優點**：避免遞迴開銷，空間更可控

### 4.2 Natural Merge Sort

利用資料中已存在的「自然有序段（runs）」：

```
原始：[3, 5, 7, 1, 2, 8, 4, 6]
Runs：[3, 5, 7] | [1, 2, 8] | [4, 6]
合併 runs 而非單一元素
```

**Timsort**（Python/Java 預設排序）就是基於此思想。

### 4.3 小規模切換插入排序

當子陣列較小時（如 n < 16），切換到 Insertion Sort：

```python
def merge_sort_optimized(arr, threshold=16):
    if len(arr) <= threshold:
        return insertion_sort(arr)

    mid = len(arr) // 2
    left = merge_sort_optimized(arr[:mid])
    right = merge_sort_optimized(arr[mid:])

    return merge(left, right)
```

**原因**：小規模時 Insertion Sort 的常數因子更小

## 5. Merge Sort 應用

### 5.1 計算逆序對（Inversion Count）

逆序對定義：i < j 但 A[i] > A[j]

```python
def count_inversions(arr):
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2
    left, left_inv = count_inversions(arr[:mid])
    right, right_inv = count_inversions(arr[mid:])
    merged, split_inv = merge_and_count(left, right)

    return merged, left_inv + right_inv + split_inv

def merge_and_count(left, right):
    result = []
    inversions = 0
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            inversions += len(left) - i  # 關鍵！
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result, inversions
```

### 5.2 外部排序（External Sort）

當資料太大無法放入記憶體時：
1. 將資料分成可放入記憶體的區塊
2. 各區塊用內部排序
3. 用 k-way merge 合併區塊

### 5.3 排序鏈結串列

Merge Sort 特別適合鏈結串列（不需要隨機存取）

```python
def merge_sort_linked_list(head):
    if not head or not head.next:
        return head

    # 找中點
    mid = get_middle(head)
    right_head = mid.next
    mid.next = None

    # 遞迴排序
    left = merge_sort_linked_list(head)
    right = merge_sort_linked_list(right_head)

    # 合併
    return merge_linked_lists(left, right)
```

## 6. 遞迴式求解方法比較

以 T(n) = 2T(n/2) + n 為例：

### 6.1 迭代法（Iteration/Substitution）

```
T(n) = 2T(n/2) + n
     = 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n
     = 4[2T(n/8) + n/4] + 2n = 8T(n/8) + 3n
     = 2^k × T(n/2^k) + k×n

令 n = 2^k，則 k = log n，T(1) = 1
T(n) = n × 1 + n log n = O(n log n)
```

### 6.2 遞迴樹法

視覺化每層的工作量，加總所有層。

### 6.3 主定理

直接套用公式判斷 Case。

## 7. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `merge_sort.py` | Merge Sort 各種實作 |
| `inversion_count.py` | 逆序對計算 |
| `external_sort.py` | 外部排序模擬 |

## 8. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 912 | Sort an Array | Medium | 基本實作 |
| 148 | Sort List | Medium | 鏈結串列排序 |
| 315 | Count of Smaller Numbers | Hard | 逆序對變體 |
| 493 | Reverse Pairs | Hard | 逆序對變體 |
| 23 | Merge k Sorted Lists | Hard | k-way merge |
| 88 | Merge Sorted Array | Easy | 合併技巧 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析 Merge Sort 的時間與空間複雜度 |
| 112 | 交大資工 | 用遞迴樹法分析 T(n) = 2T(n/2) + n |
| 111 | 台大資工 | 證明 Merge Sort 是穩定排序 |
| 111 | 清大資工 | 改良 Merge Sort 減少空間使用 |
| 110 | 成大資工 | 用 Merge Sort 計算逆序對 |

## 9. 重要觀念

### 9.1 分治法的適用條件

1. **問題可分解**：能分成較小的同類型子問題
2. **子問題獨立**：子問題之間沒有重疊
3. **解可合併**：子問題的解能有效合併

### 9.2 Merge Sort vs Quick Sort

| 特性 | Merge Sort | Quick Sort |
|------|------------|------------|
| 最壞時間 | O(n log n) | O(n²) |
| 平均時間 | O(n log n) | O(n log n) |
| 空間 | O(n) | O(log n) |
| 穩定性 | 穩定 | 不穩定 |
| Cache 效率 | 較差 | 較好 |
| 實務速度 | 稍慢 | 通常較快 |

## 10. 延伸閱讀

- CLRS Chapter 2.3: Designing Algorithms (Merge Sort)
- CLRS Chapter 4: Divide-and-Conquer
- 本 repo `/03-divide-and-conquer/03-quick-sort-analysis`
