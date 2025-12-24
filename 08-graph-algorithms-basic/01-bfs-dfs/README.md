# 廣度優先搜尋與深度優先搜尋（BFS & DFS）

## 1. 概述（Overview）

圖的遍歷（graph traversal）是圖論演算法的基礎。BFS 與 DFS 是最重要的兩種遍歷策略，許多進階演算法（如拓撲排序、強連通分量、最短路徑）皆以它們為核心框架。

## 2. 圖的表示法（Graph Representation）

### 鄰接矩陣（Adjacency Matrix）
- 使用二維陣列 `adj[i][j]` 表示頂點 i 到 j 是否有邊
- 空間複雜度：O(V²)
- 適合稠密圖（dense graph）

### 鄰接串列（Adjacency List）
- 使用陣列或字典儲存每個頂點的鄰居列表
- 空間複雜度：O(V + E)
- 適合稀疏圖（sparse graph）
- **本單元程式碼以鄰接串列為主要實作方式**

> 📌 資料結構細節請參考 tw-gradcs-data-structures 中的「圖的表示法」單元

## 3. 廣度優先搜尋（Breadth-First Search, BFS）

### 3.1 核心概念

BFS 使用佇列（queue）實現「層序遍歷（level-order traversal）」：
- 從起點開始，先訪問所有距離為 1 的頂點
- 再訪問距離為 2 的頂點，依此類推
- 時間複雜度：**O(V + E)**
- 空間複雜度：**O(V)**

### 3.2 演算法步驟

```
BFS(G, s):
    1. 初始化：
       - 建立佇列 Q，將起始頂點 s 加入
       - 標記 s 為已訪問（visited）
       - 設定 distance[s] = 0

    2. 當佇列不為空時：
       - 取出佇列前端的頂點 u
       - 對於 u 的每個鄰居 v：
           若 v 未被訪問：
             - 標記 v 為已訪問
             - distance[v] = distance[u] + 1
             - predecessor[v] = u
             - 將 v 加入佇列

    3. 重複直到佇列為空
```

### 3.3 應用場景

| 應用 | 說明 |
|------|------|
| 無權圖最短路徑 | BFS 找到的路徑即為最短路徑 |
| 連通分量 | 從未訪問頂點開始 BFS |
| 二分圖檢測 | 用兩色交替著色 |
| 網格問題 | 迷宮、島嶼計數等 |

## 4. 深度優先搜尋（Depth-First Search, DFS）

### 4.1 核心概念

DFS 使用堆疊（stack）或遞迴實現「深入探索」：
- 盡可能深入訪問，直到無路可走
- 再回溯（backtrack）到上一個頂點繼續探索
- 時間複雜度：**O(V + E)**
- 空間複雜度：**O(V)**（遞迴深度或顯式堆疊）

### 4.2 演算法步驟（遞迴版本）

```
DFS(G):
    for each vertex u in G:
        if u is not visited:
            DFS-Visit(u)

DFS-Visit(u):
    1. 標記 u 為已訪問
    2. 記錄發現時間 discovery[u] = ++time
    3. 對於 u 的每個鄰居 v：
         若 v 未被訪問：
           predecessor[v] = u
           DFS-Visit(v)
    4. 記錄完成時間 finish[u] = ++time
```

### 4.3 DFS 的時間戳記（Timestamps）

| 時間戳記 | 說明 |
|----------|------|
| 發現時間（discovery time, d[v]） | 首次到達頂點 v 的時間 |
| 完成時間（finish time, f[v]） | 處理完 v 所有後代的時間 |

**括號定理（Parenthesis Theorem）**：對於任意兩頂點 u, v，以下三種情況恰有一種成立：
1. [d[u], f[u]] 與 [d[v], f[v]] 完全不相交
2. [d[u], f[u]] 完全包含於 [d[v], f[v]]
3. [d[v], f[v]] 完全包含於 [d[u], f[u]]

### 4.4 邊的分類（Edge Classification）

| 邊類型 | 英文 | 定義 | 判定條件 |
|--------|------|------|----------|
| 樹邊 | Tree Edge | DFS 樹中的邊 | v 是第一次被發現 |
| 反向邊 | Back Edge | 指向祖先的邊 | v 已訪問但未完成 |
| 前向邊 | Forward Edge | 指向後代的非樹邊 | d[u] < d[v]（有向圖） |
| 交叉邊 | Cross Edge | 其他情況 | d[u] > d[v]（有向圖） |

**重要**：反向邊的存在代表圖中有環（cycle）！

### 4.5 應用場景

| 應用 | 關鍵觀察 |
|------|----------|
| 環路檢測 | 發現反向邊即有環 |
| 拓撲排序 | 按完成時間逆序排列 |
| 強連通分量 | Kosaraju 或 Tarjan 演算法 |
| 關節點與橋 | low 值分析 |
| 迷宮求解 | 回溯法的基礎 |

## 5. BFS vs DFS 比較

| 特性 | BFS | DFS |
|------|-----|-----|
| 資料結構 | 佇列（Queue） | 堆疊（Stack）/ 遞迴 |
| 遍歷順序 | 層序（Level-order） | 深度優先 |
| 最短路徑 | ✓ 適用於無權圖 | ✗ 不保證最短 |
| 空間使用 | 可能較大（存整層） | 通常較小（遞迴深度） |
| 適合問題 | 最短路徑、層級搜尋 | 連通性、拓撲、迴路檢測 |

## 6. 複雜度分析（Complexity Analysis）

### 時間複雜度

兩者皆為 **O(V + E)**：
- 每個頂點最多被訪問一次：O(V)
- 每條邊最多被檢查一次：O(E)

### 空間複雜度

- BFS：O(V)（佇列 + visited 陣列）
- DFS：O(V)（遞迴堆疊或顯式堆疊 + visited 陣列）

## 7. 程式檔案說明

### Python (`/python`)

| 檔案 | 說明 |
|------|------|
| `graph_representation.py` | 圖的鄰接串列表示與建構 |
| `bfs.py` | BFS 實作與最短路徑範例 |
| `dfs.py` | DFS 遞迴與迭代版本 |
| `dfs_applications.py` | DFS 應用：環路檢測、時間戳記 |

### C++ (`/cpp`)

| 檔案 | 說明 |
|------|------|
| `graph.hpp` | 圖的類別定義（模板） |
| `bfs.cpp` | BFS 實作 |
| `dfs.cpp` | DFS 實作與應用 |

### 其他語言

Java、JavaScript、C、C# 結構類似，請參閱各資料夾。

## 8. 相依資料結構

- 📌 佇列（Queue）：參考 tw-gradcs-data-structures `/03-queue`
- 📌 堆疊（Stack）：參考 tw-gradcs-data-structures `/02-stack`
- 📌 圖的表示法：參考 tw-gradcs-data-structures `/08-graph-representations`

## 9. 延伸閱讀

- CLRS Chapter 22: Elementary Graph Algorithms
- 拓撲排序：本 repo `/08-graph-algorithms-basic/02-topological-sort`
- 強連通分量：本 repo `/09-graph-algorithms-advanced/01-strongly-connected-components`

## 10. 經典考題方向

1. 給定圖，寫出 BFS/DFS 遍歷順序
2. 分析 BFS/DFS 在特定圖上的時間戳記
3. 利用 DFS 判斷有向圖是否有環
4. BFS 求無權圖最短路徑並重建路徑
5. 證明 BFS 在無權圖找到最短路徑的正確性

## 11. 相關練習題目

### LeetCode 對應題目

| 題號 | 題目名稱 | 難度 | 對應觀念 |
|------|----------|------|----------|
| 200 | Number of Islands | Medium | DFS/BFS 網格遍歷 |
| 133 | Clone Graph | Medium | BFS 圖的複製 |
| 994 | Rotting Oranges | Medium | BFS 多源點層序 |
| 547 | Number of Provinces | Medium | 連通分量 DFS |
| 695 | Max Area of Island | Medium | DFS 計算連通區域 |
| 207 | Course Schedule | Medium | DFS 環路檢測 |
| 210 | Course Schedule II | Medium | 拓撲排序（見下一單元） |
| 785 | Is Graph Bipartite? | Medium | BFS/DFS 二分圖檢測 |
| 841 | Keys and Rooms | Medium | DFS 可達性分析 |
| 1306 | Jump Game III | Medium | BFS 可達性 |

### 台灣研究所歷屆考題

| 年度 | 學校 | 題目摘要 |
|------|------|----------|
| 112 | 台大資工 | 給定鄰接矩陣，寫出 BFS 與 DFS 遍歷順序 |
| 112 | 交大資工 | 分析 DFS 在特定圖上的時間戳記 |
| 111 | 台大資工 | BFS 求無權圖最短路徑，證明正確性 |
| 111 | 清大資工 | 利用 DFS 反向邊判斷有向圖是否有環 |
| 110 | 成大資工 | BFS 與 DFS 時間/空間複雜度比較 |
| 110 | 中央資工 | DFS 邊的分類（樹邊、反向邊、交叉邊） |
| 109 | 台大資工 | 設計演算法判斷無向圖連通性，分析複雜度 |
