# 進階圖論演算法（Graph Algorithms - Advanced）

本章涵蓋進階圖論演算法，包括最短路徑、最小生成樹、網路流等重要主題。

## 學習目標

- 掌握強連通分量（SCC）的演算法
- 理解各種最短路徑演算法的適用場景
- 學會最小生成樹（MST）的 Prim 和 Kruskal 演算法
- 認識網路流（Network Flow）的基本概念

## 單元列表

| 單元 | 主題 | 時間複雜度 |
|------|------|-----------|
| [01-strongly-connected-components](./01-strongly-connected-components/) | 強連通分量 | O(V + E) |
| [02-dijkstra](./02-dijkstra/) | Dijkstra 演算法 | O((V+E) log V) |
| [03-bellman-ford](./03-bellman-ford/) | Bellman-Ford 演算法 | O(VE) |
| [04-floyd-warshall](./04-floyd-warshall/) | Floyd-Warshall 演算法 | O(V³) |
| [05-mst-prim-kruskal](./05-mst-prim-kruskal/) | 最小生成樹 | O(E log V) |
| [06-articulation-points-bridges](./06-articulation-points-bridges/) | 關節點與橋 | O(V + E) |
| [07-network-flow](./07-network-flow/) | 網路流 | O(VE²) Edmonds-Karp |
| [08-euler-hamilton-paths](./08-euler-hamilton-paths/) | 歐拉與漢米爾頓路徑 | 各異 |
| [09-johnson-algorithm](./09-johnson-algorithm/) | Johnson 演算法 [進階] | O(V² log V + VE) |

## 最短路徑演算法比較

| 演算法 | 適用場景 | 負邊 | 時間複雜度 |
|--------|----------|------|-----------|
| BFS | 無權圖 | - | O(V + E) |
| Dijkstra | 非負權圖 | ✗ | O((V+E) log V) |
| Bellman-Ford | 任意權圖 | ✓ | O(VE) |
| Floyd-Warshall | 全點對 | ✓ | O(V³) |
| Johnson | 稀疏全點對 | ✓ | O(V² log V + VE) |

## MST 演算法比較

| 演算法 | 策略 | 資料結構 | 時間複雜度 |
|--------|------|----------|-----------|
| Prim | 從頂點擴展 | 優先佇列 | O(E log V) |
| Kruskal | 按邊排序 | Union-Find | O(E log E) |

## 網路流重要概念

- 最大流最小割定理（Max-Flow Min-Cut Theorem）
- 增廣路徑（Augmenting Path）
- 殘餘圖（Residual Graph）
- 二分圖最大匹配

## 對應 CLRS 章節

- Chapter 21: Minimum Spanning Trees
- Chapter 22: Single-Source Shortest Paths
- Chapter 23: All-Pairs Shortest Paths
- Chapter 24: Maximum Flow

## 相依資料結構

- 優先佇列（Priority Queue）：參考 tw-gradcs-data-structures `/05-heap`
- Union-Find（併查集）：參考 tw-gradcs-data-structures `/10-union-find`
