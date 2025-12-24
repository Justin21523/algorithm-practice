# 基礎圖論演算法（Graph Algorithms - Basic）

本章介紹圖論的基礎演算法，這些是進階圖論演算法的重要基礎。

## 學習目標

- 掌握圖的遍歷演算法：BFS 與 DFS
- 理解拓撲排序（Topological Sort）的應用
- 學會無權圖的最短路徑演算法
- 認識連通分量與二分圖的判定方法

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-bfs-dfs](./01-bfs-dfs/) | 廣度/深度優先搜尋 | O(V + E) |
| [02-topological-sort](./02-topological-sort/) | 拓撲排序 | O(V + E) |
| [03-shortest-path-unweighted](./03-shortest-path-unweighted/) | 無權圖最短路徑 | O(V + E) |
| [04-connected-components](./04-connected-components/) | 連通分量 | O(V + E) |
| [05-bipartite-check](./05-bipartite-check/) | 二分圖檢測 | O(V + E) |

## 圖的表示法

| 表示法 | 空間 | 邊查詢 | 遍歷鄰居 | 適用場景 |
|--------|------|--------|----------|----------|
| 鄰接矩陣 | O(V²) | O(1) | O(V) | 稠密圖 |
| 鄰接串列 | O(V+E) | O(degree) | O(degree) | 稀疏圖 |
| 邊列表 | O(E) | O(E) | O(E) | 特殊演算法 |

## BFS vs DFS 比較

| 特性 | BFS | DFS |
|------|-----|-----|
| 資料結構 | 佇列（Queue） | 堆疊（Stack）/遞迴 |
| 空間複雜度 | O(V) | O(V) |
| 最短路徑 | 適用無權圖 | 不保證最短 |
| 應用 | 最短路徑、層級遍歷 | 拓撲排序、SCC、環路檢測 |

## DFS 應用總覽

| 應用 | 關鍵觀察 |
|------|----------|
| 環路檢測 | 發現反向邊（back edge） |
| 拓撲排序 | 按完成時間逆序排列 |
| 強連通分量 | 兩次 DFS（Kosaraju/Tarjan） |
| 關節點/橋 | low 值的分析 |

## 對應 CLRS 章節

- Chapter 20: Elementary Graph Algorithms

## 相依資料結構

- 佇列（Queue）：參考 tw-gradcs-data-structures `/03-queue`
- 堆疊（Stack）：參考 tw-gradcs-data-structures `/02-stack`
- 圖的表示法：參考 tw-gradcs-data-structures `/08-graph-representations`
