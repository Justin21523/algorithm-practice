# 二分搜尋（Binary Search）

## 1. 概述（Overview）

二分搜尋是分治法最基本且重要的應用。核心思想是：每次將搜尋範圍減半。

**前提條件**：資料必須是**已排序**的。

**時間複雜度**：O(log n)
**空間複雜度**：O(1)（迭代）或 O(log n)（遞迴）

## 2. 基本二分搜尋

### 2.1 問題定義

在已排序陣列中找目標值 target 的位置。若存在回傳索引，否則回傳 -1。

### 2.2 迭代版本

```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2  # 避免溢位

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
```

### 2.3 遞迴版本

```python
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1

    mid = left + (right - left) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
```

### 2.4 複雜度分析

**遞迴式**：T(n) = T(n/2) + O(1)

使用主定理：
- a = 1, b = 2, f(n) = O(1)
- log_b(a) = 0
- f(n) = Θ(n^0) → Case 2

**T(n) = Θ(log n)**

## 3. 二分搜尋變體

### 3.1 找第一個等於 target 的位置（Lower Bound）

```python
def lower_bound(arr, target):
    """找第一個 >= target 的位置"""
    left, right = 0, len(arr)

    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left
```

### 3.2 找最後一個等於 target 的位置（Upper Bound）

```python
def upper_bound(arr, target):
    """找第一個 > target 的位置"""
    left, right = 0, len(arr)

    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid

    return left
```

### 3.3 找第一個 >= target（左邊界）

```python
def find_first_ge(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] >= target:
            right = mid
        else:
            left = mid + 1
    return left
```

### 3.4 找最後一個 <= target（右邊界）

```python
def find_last_le(arr, target):
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] > target:
            right = mid
        else:
            left = mid + 1
    return left - 1
```

## 4. 二分搜尋模板總結

### 4.1 模板一：標準搜尋

```python
while left <= right:
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

**特點**：
- 終止條件：left > right
- 每次排除 mid
- 適合精確查找

### 4.2 模板二：左邊界搜尋

```python
while left < right:
    mid = (left + right) // 2
    if condition(mid):
        right = mid
    else:
        left = mid + 1
return left
```

**特點**：
- 終止條件：left == right
- 找「第一個滿足條件」的位置
- 適合找邊界

### 4.3 模板三：右邊界搜尋

```python
while left < right:
    mid = (left + right + 1) // 2  # 注意 +1
    if condition(mid):
        left = mid
    else:
        right = mid - 1
return left
```

**特點**：
- 終止條件：left == right
- 找「最後一個滿足條件」的位置
- mid 要 +1 避免死迴圈

## 5. 進階應用

### 5.1 旋轉排序陣列搜尋

```python
def search_rotated(arr, target):
    """在旋轉排序陣列中搜尋"""
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        # 判斷哪半部是有序的
        if arr[left] <= arr[mid]:  # 左半有序
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # 右半有序
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
```

### 5.2 尋找峰值

```python
def find_peak(arr):
    """找任一個峰值（比鄰居大）"""
    left, right = 0, len(arr) - 1

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < arr[mid + 1]:
            left = mid + 1  # 峰值在右邊
        else:
            right = mid     # 峰值在左邊（含 mid）

    return left
```

### 5.3 搜尋插入位置

```python
def search_insert(arr, target):
    """找 target 應該插入的位置"""
    left, right = 0, len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left
```

### 5.4 在答案上二分（Binary Search on Answer）

當答案具有單調性時，可以在可能的答案範圍上進行二分。

```python
def binary_search_on_answer(check, lo, hi):
    """
    找最小的 x 使得 check(x) 為 True
    假設：若 check(x) 為 True，則 check(x+1) 也為 True
    """
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

**範例**：分配糖果使最小值最大化、木頭切割等。

## 6. 常見錯誤與陷阱

### 6.1 整數溢位

```python
# 錯誤
mid = (left + right) / 2  # 可能溢位

# 正確
mid = left + (right - left) // 2
```

### 6.2 死迴圈

```python
# 當 left = mid 時，若 left + 1 == right，可能死迴圈
# 解法：mid = (left + right + 1) // 2
```

### 6.3 邊界條件

- `while left <= right` vs `while left < right`
- `right = mid` vs `right = mid - 1`
- 初始值：`right = len(arr)` vs `right = len(arr) - 1`

## 7. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `binary_search_basic.py` | 基本二分搜尋實作 |
| `binary_search_variants.py` | 二分搜尋變體 |
| `binary_search_applications.py` | 進階應用範例 |

## 8. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 704 | Binary Search | Easy | 基本二分 |
| 35 | Search Insert Position | Easy | 插入位置 |
| 34 | Find First and Last Position | Medium | 邊界搜尋 |
| 33 | Search in Rotated Sorted Array | Medium | 旋轉陣列 |
| 153 | Find Minimum in Rotated Array | Medium | 旋轉陣列 |
| 162 | Find Peak Element | Medium | 峰值搜尋 |
| 69 | Sqrt(x) | Easy | 答案二分 |
| 875 | Koko Eating Bananas | Medium | 答案二分 |
| 1011 | Capacity To Ship Packages | Medium | 答案二分 |
| 4 | Median of Two Sorted Arrays | Hard | 二分技巧 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 寫出二分搜尋並分析時間複雜度 |
| 112 | 交大資工 | 在旋轉陣列中找最小值 |
| 111 | 台大資工 | 二分搜尋找第一個 >= x 的位置 |
| 111 | 清大資工 | 證明二分搜尋的正確性（迴圈不變式） |
| 110 | 成大資工 | 分析二分搜尋的最壞/平均比較次數 |

## 9. 二分搜尋思維框架

### 9.1 識別二分問題

1. **有序性**：資料有序或答案有單調性
2. **可二分**：可以透過條件判斷縮小一半範圍
3. **有界性**：搜尋範圍有明確上下界

### 9.2 解題步驟

1. 確定搜尋範圍 [left, right]
2. 設計判斷條件
3. 決定如何縮小範圍
4. 處理邊界情況

## 10. 延伸閱讀

- CLRS Chapter 2: Binary Search
- 三分搜尋（Ternary Search）- 用於單峰函數
- 本 repo `/03-divide-and-conquer/02-merge-sort-and-recurrences`
