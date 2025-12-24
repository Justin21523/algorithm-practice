# 進階資料結構演算法（Advanced Data Structure Algorithms）

本章介紹使用進階資料結構來實現高效演算法的技術。

## 學習目標

- 學會使用 Union-Find 解決連通性問題
- 掌握 Segment Tree 和 Fenwick Tree 的區間查詢技巧
- 理解平衡 BST 的擴充（augmentation）技術
- 認識 LCA 與 RMQ 問題的各種解法

## 單元列表

| 單元 | 主題 | 應用場景 |
|------|------|----------|
| [01-union-find-applications](./01-union-find-applications/) | Union-Find 應用 | Kruskal MST、連通分量 |
| [02-segment-tree-applications](./02-segment-tree-applications/) | 線段樹應用 | 區間查詢、區間修改 |
| [03-fenwick-tree-applications](./03-fenwick-tree-applications/) | 樹狀陣列應用 | 前綴和、逆序對 |
| [04-balanced-bst-augmentation](./04-balanced-bst-augmentation/) | 平衡 BST 擴充 | 順序統計樹 |
| [05-lca-and-rmq](./05-lca-and-rmq/) | LCA 與 RMQ [進階] | 最近共同祖先、區間最值 |

## 資料結構與演算法對應

| 資料結構 | 典型演算法應用 |
|----------|----------------|
| Union-Find | Kruskal MST、動態連通性 |
| Segment Tree | 區間最值、區間和、懶惰傳播 |
| Fenwick Tree | 動態前綴和、逆序對計數 |
| Order Statistic Tree | 第 k 小元素、排名查詢 |
| Sparse Table | 靜態 RMQ |

## 複雜度比較

| 操作 | Union-Find | Segment Tree | Fenwick Tree |
|------|------------|--------------|--------------|
| 建構 | O(n) | O(n) | O(n) |
| 查詢 | O(α(n)) | O(log n) | O(log n) |
| 更新 | O(α(n)) | O(log n) | O(log n) |

## 對應 CLRS 章節

- Chapter 19: Data Structures for Disjoint Sets
- Chapter 13: Red-Black Trees (Augmentation)

## 相依資料結構

所有進階資料結構的實作細節請參考 tw-gradcs-data-structures：

- Union-Find（併查集）：`/10-union-find`
- Segment Tree（線段樹）：`/11-segment-tree`
- Fenwick Tree（樹狀陣列）：`/12-fenwick-tree`
- Red-Black Tree（紅黑樹）：`/09-red-black-tree`
