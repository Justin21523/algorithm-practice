# 最近點對問題（Closest Pair Problem）

## 1. 概述（Overview）

**問題定義**：給定平面上 n 個點，找出距離最近的兩個點。

這是計算幾何（computational geometry）的經典問題，也是分治法的精彩應用。

**應用場景**：
- 碰撞檢測（collision detection）
- 群聚分析（clustering）
- 電腦圖形學
- 地理資訊系統（GIS）

## 2. 暴力法（Brute Force）

### 2.1 演算法

```python
def closest_pair_brute_force(points):
    min_dist = float('inf')
    n = len(points)

    for i in range(n):
        for j in range(i + 1, n):
            d = distance(points[i], points[j])
            if d < min_dist:
                min_dist = d
                pair = (points[i], points[j])

    return pair, min_dist
```

### 2.2 複雜度

- **時間複雜度**：O(n²)
- **空間複雜度**：O(1)

檢查所有 C(n, 2) = n(n-1)/2 對點

## 3. 分治法（Divide and Conquer）

### 3.1 核心思想

1. **Divide**：將點按 x 座標排序，用中線分成左右兩半
2. **Conquer**：遞迴找左右兩半的最近點對
3. **Combine**：檢查跨越中線的點對

**難點**：合併步驟如何做到 O(n)？

### 3.2 演算法流程

```
ClosestPair(P):
    1. 若 |P| ≤ 3，用暴力法
    2. 將 P 按 x 座標分成 PL 和 PR
    3. dL = ClosestPair(PL)
    4. dR = ClosestPair(PR)
    5. d = min(dL, dR)
    6. 找出在中線 ±d 範圍內的點（strip）
    7. 在 strip 中找最近點對 d'
    8. 回傳 min(d, d')
```

### 3.3 關鍵觀察：Strip 的處理

中線附近的「strip」區域寬度為 2d：

```
        |←--d--→|←--d--→|
        |       |       |
   左半 |  strip 區域   | 右半
        |       |       |
        |   中線 L      |
```

**關鍵引理**：對於 strip 中按 y 座標排序的點，每個點只需檢查後面最多 **7 個**點！

### 3.4 為何只需檢查 7 個點？

考慮 strip 中一個點 p，在 y 方向上距離 p 不超過 d 的區域：
- 這個區域大小是 2d × d
- 可以分成 8 個 (d/2) × (d/2) 的格子
- 每個格子最多 1 個點（否則同側距離 < d，矛盾）
- 所以最多 8 個點，扣除 p 自己最多 7 個

```
    d    d
   ←--→←--→
   ┌───┬───┐ ↑
   │   │   │ d/2
   ├───┼───┤
   │   │   │ d/2
   ├───┼───┤ p 在這行
   │   │   │ d/2
   ├───┼───┤
   │   │   │ d/2
   └───┴───┘ ↓
```

### 3.5 遞迴式與複雜度

```
T(n) = 2T(n/2) + O(n)
```

- **2T(n/2)**：遞迴處理左右兩半
- **O(n)**：
  - 找 strip 中的點：O(n)
  - Strip 內比較：每點檢查 O(1) 個點，共 O(n)

使用主定理：**T(n) = O(n log n)**

## 4. 詳細演算法

### 4.1 預處理

```python
# 兩份排序好的點
Px = sorted(points, key=lambda p: p.x)  # 按 x 排序
Py = sorted(points, key=lambda p: p.y)  # 按 y 排序
```

### 4.2 分割維護 y 排序

分割時維護 y 排序的特性：

```python
def split_by_x(Py, mid_x):
    """將 Py 分成 x < mid_x 和 x >= mid_x 兩部分，保持 y 排序"""
    Py_left = [p for p in Py if p.x < mid_x]
    Py_right = [p for p in Py if p.x >= mid_x]
    return Py_left, Py_right
```

### 4.3 Strip 處理

```python
def closest_in_strip(strip, d):
    """在 strip 中找最近點對，strip 按 y 排序"""
    min_d = d

    for i in range(len(strip)):
        j = i + 1
        while j < len(strip) and strip[j].y - strip[i].y < d:
            dist = distance(strip[i], strip[j])
            if dist < min_d:
                min_d = dist
            j += 1

    return min_d
```

## 5. 三維推廣

最近點對問題可推廣到更高維度：

| 維度 | 時間複雜度 |
|------|-----------|
| 1D | O(n log n)（排序後檢查相鄰） |
| 2D | O(n log n)（分治法） |
| 3D | O(n log n)（分治法） |
| kD | O(n log^(k-1) n)（更複雜） |

## 6. 隨機化演算法

也存在期望 O(n) 的隨機化演算法：
1. 隨機打亂點
2. 使用 grid-based 方法
3. 詳見 Rabin 的隨機化幾何演算法

## 7. 程式檔案說明

| 檔案 | 說明 |
|------|------|
| `closest_pair.py` | 暴力法、分治法實作與視覺化 |

## 8. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 973 | K Closest Points to Origin | Medium | 距離計算 |
| 1779 | Find Nearest Point Same Axis | Easy | 點的距離 |
| 1030 | Matrix Cells in Distance Order | Easy | 曼哈頓距離 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 分析最近點對分治演算法的時間複雜度 |
| 111 | 交大資工 | 證明 strip 中每點只需檢查 O(1) 個點 |
| 111 | 清大資工 | 寫出最近點對的分治演算法虛擬碼 |
| 110 | 成大資工 | 三維空間最近點對的複雜度 |

## 9. 重要觀念

### 9.1 分治法的精髓

最近點對問題展示了分治法的關鍵技巧：
1. **預處理**：先排序，後續分割維護有序性
2. **合併的挑戰**：如何有效處理跨越分界的情況
3. **幾何觀察**：利用問題特性減少比較次數

### 9.2 常見錯誤

1. **忘記處理 strip**：只比較左右兩半是不夠的
2. **Strip 處理不當**：需要按 y 排序
3. **邊界條件**：n ≤ 3 時用暴力法

### 9.3 與其他演算法的比較

| 方法 | 時間複雜度 | 備註 |
|------|-----------|------|
| 暴力法 | O(n²) | 簡單但慢 |
| 分治法 | O(n log n) | 經典方法 |
| 隨機化 | O(n) 期望 | 較複雜 |
| Sweep Line | O(n log n) | 另一種方法 |

## 10. 延伸閱讀

- CLRS Chapter 33.4: Finding the closest pair of points
- Computational Geometry: Algorithms and Applications
- 本 repo `/11-numerical-and-geometry/04-computational-geometry-basics`
