# 貪婪法（Greedy Algorithms）

貪婪法在每一步選擇當前最佳的選項，期望最終達到全域最佳解。

## 學習目標

- 理解貪婪法的核心思想與適用條件
- 掌握貪婪選擇性質（Greedy Choice Property）的證明方法
- 學會經典貪婪演算法的設計與分析
- 認識擬陣理論（Matroid Theory）的進階應用

## 單元列表

| 單元 | 主題 | 說明 |
|------|------|------|
| [01-greedy-basics-and-proofs](./01-greedy-basics-and-proofs/) | 貪婪基礎與證明 | 貪婪選擇、交換論證 |
| [02-activity-selection](./02-activity-selection/) | 活動選擇問題 | 經典貪婪範例 |
| [03-huffman-coding](./03-huffman-coding/) | 霍夫曼編碼 | 最佳前綴碼 |
| [04-fractional-knapsack](./04-fractional-knapsack/) | 分數背包問題 | 與 0/1 背包的比較 |
| [05-job-scheduling](./05-job-scheduling/) | 工作排程 | 最小化延遲 |
| [06-matroid-theory](./06-matroid-theory/) | 擬陣理論 [進階] | 貪婪法的理論基礎 |

## 貪婪法 vs 動態規劃

| 特性 | 貪婪法 | 動態規劃 |
|------|--------|----------|
| 選擇方式 | 每步選當前最佳 | 考慮所有可能 |
| 是否回溯 | 否 | 是（隱式） |
| 證明難度 | 較難（需證明正確性） | 較易 |
| 效率 | 通常更快 | 可能較慢 |
| 適用問題 | 有貪婪選擇性質 | 有最優子結構 |

## 貪婪法正確性證明方法

### 1. 貪婪選擇性質（Greedy Choice Property）
證明存在一個最佳解包含貪婪選擇。

### 2. 交換論證（Exchange Argument）
證明將任意最佳解轉換為貪婪解不會變差。

### 3. 歸納法（Induction）
證明在每一步，貪婪選擇保持最優性。

## 經典貪婪演算法

| 問題 | 貪婪策略 | 時間複雜度 |
|------|----------|-----------|
| 活動選擇 | 選最早結束的活動 | O(n log n) |
| Huffman | 合併頻率最小的兩節點 | O(n log n) |
| 分數背包 | 選 CP 值最高的物品 | O(n log n) |
| Dijkstra | 選距離最小的頂點 | O(E log V) |
| Prim/Kruskal | 選權重最小的邊 | O(E log V) |

## 對應 CLRS 章節

- Chapter 15: Greedy Algorithms

## 相依資料結構

- 優先佇列（Priority Queue / Heap）：參考 tw-gradcs-data-structures `/05-heap`
